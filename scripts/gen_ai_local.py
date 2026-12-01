"""Sinh ảnh ứng viên G1–G5 trên GPU máy (model họ SD 1.5 fp16, vừa 4 GB VRAM).

Mặc định Realistic Vision V5.1 (--model rv51) -> out/candidates/; SD 1.5 gốc (--model sd15) -> out/candidates_sd15/.
Ảnh lưu kèm gen_log.csv; chạy lại sẽ bỏ qua ảnh đã có.
Chọn ảnh xong thì chạy:  python scripts/gen_ai_local.py --select --reject g1_03.png:"lý do" ...
"""
import argparse
import csv
import shutil
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["file", "group", "model", "seed", "steps", "guidance", "width", "height", "prompt", "negative_prompt"]

MODELS = {
    # tên: (model id, VAE riêng hoặc None, thư mục ứng viên)
    "rv51": ("SG161222/Realistic_Vision_V5.1_noVAE", "stabilityai/sd-vae-ft-mse", "candidates"),
    "sd15": ("stable-diffusion-v1-5/stable-diffusion-v1-5", None, "candidates_sd15"),
}
WIDTH, HEIGHT, STEPS, GUIDANCE, SEED_BASE = 768, 432, 30, 6.0, 1700

# Chủ thể đặt ĐẦU prompt (CLIP chú ý phần đầu nhiều hơn); kiểu ảnh dashcam đặt sau.
STYLE = "dashcam photo from inside a car, eye level, wide angle, RAW photo, photorealistic, natural colors, sharp focus"
NEGATIVE = ("cartoon, illustration, anime, painting, 3d render, cgi, drawing, "
            "deformed, distorted, disfigured, bad anatomy, extra limbs, extra legs, floating person, mutated hands, "
            "fused bodies, deformed car, extra wheels, motion blur, bokeh, long exposure, light trails, "
            "blurry, lowres, text, watermark, logo, aerial view, top-down view, drone shot")
PROMPTS = {
    "g1": [  # Trẻ em xuất hiện từ sau xe buýt đang đỗ (bản 2: xe buýt ở gần, trẻ ló ra từ đầu xe)
        "a parked bus close ahead on the right side of the road, a young Vietnamese child stepping out from in front of the bus into the lane, residential street in Vietnam, daytime",
        "a stopped yellow school bus at the curb ahead, a little girl with a backpack walking out from behind the bus onto the road, Vietnamese street, afternoon",
        "a large city bus parked at a bus stop ahead, a small boy running out from behind the bus across the road, Vietnamese town street, overcast day",
        "a white minibus parked ahead on the left, a child emerging from behind the rear of the bus into the street, Vietnamese neighborhood, morning",
    ],
    "g2": [  # Đêm mưa, người băng qua đường
        "a pedestrian holding an umbrella walking across the road at night in heavy rain, Hanoi street, wet asphalt with reflections, streetlights, car ahead",
        "a person wearing a raincoat crossing the street in front of the car at night, heavy rain, Vietnamese city street, puddles, bus in the background",
        "two pedestrians crossing a zebra crossing at night in pouring rain, cars stopped, wet road reflecting streetlights, Hanoi",
        "a woman with umbrella crossing between parked cars at night, rainy Ho Chi Minh City street, raindrops on windshield, street lamps",
    ],
    "g3": [  # Ngõ hẹp ban ngày, nhiều người và xe đỗ
        "people walking in a narrow alley lined with parked cars, Vietnamese tube houses, daytime",
        "several pedestrians and a parked car and a small van in a narrow Hanoi alley, street vendors, morning light",
        "a group of people walking in the middle of a narrow residential lane in Vietnam, parked cars on one side, laundry hanging, sunny",
        "a parked car blocking half of a small alley, people standing and walking, Ho Chi Minh City alley, midday",
    ],
    "g4": [  # Sương mù hoặc ngược sáng
        "a city bus and cars ahead on a road in dense fog, a pedestrian walking on the roadside, Vietnam, low visibility",
        "a coach bus ahead in thick morning fog, cars with headlights on, a person walking on the shoulder, Vietnamese highway",
        "pedestrians crossing the street against strong backlight at sunset, sun glare, bus and cars ahead, Vietnamese city street",
        "a person walking at the roadside with low sun shining into the camera, lens flare, a car ahead, Vietnamese road at sunrise",
    ],
    "g5": [  # Giờ tan tầm đông đúc (bản 2: ngang tầm mắt, đứng trong dòng xe)
        "stuck in rush hour traffic behind a car, a city bus in the next lane, pedestrians crossing between cars, Hanoi street, view from the driver seat at ground level",
        "rear of cars ahead in a traffic jam at rush hour, a bus on the right, people walking on the sidewalk, Vietnamese city street, eye level view from behind the windshield",
        "waiting at a red light at rush hour, cars stopped ahead, a bus crossing the intersection, pedestrians on the crosswalk, Ho Chi Minh City, ground level",
        "slow evening rush hour traffic, a bus and several cars just ahead, crowd of pedestrians at the roadside, busy Vietnamese avenue at dusk, street level view",
    ],
}

def paths(model):
    cand = ROOT / "out" / MODELS[model][2]
    return cand, cand / "gen_log.csv"


def read_log(model):
    CAND, LOG = paths(model)
    if not LOG.exists():
        return {}
    with LOG.open(newline="", encoding="utf-8") as f:
        return {r["file"]: r for r in csv.DictReader(f)}


def generate(model, n, groups):
    import torch
    from diffusers import AutoencoderKL, DPMSolverMultistepScheduler, StableDiffusionPipeline

    assert torch.cuda.is_available(), "Không thấy GPU CUDA"
    model_id, vae_id, _ = MODELS[model]
    extra = {"vae": AutoencoderKL.from_pretrained(vae_id, torch_dtype=torch.float16)} if vae_id else {"variant": "fp16"}
    pipe = StableDiffusionPipeline.from_pretrained(
        model_id, torch_dtype=torch.float16, safety_checker=None, requires_safety_checker=False, **extra)
    pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, algorithm_type="dpmsolver++", solver_order=2, use_karras_sigmas=True)
    pipe.enable_attention_slicing()
    pipe.vae.enable_slicing()
    pipe = pipe.to("cuda")
    pipe.set_progress_bar_config(disable=True)

    CAND, LOG = paths(model)
    CAND.mkdir(parents=True, exist_ok=True)
    rows = read_log(model)
    for gi, group in enumerate(PROMPTS, start=1):
        if groups and group not in groups:
            continue
        variants = PROMPTS[group]
        for i in range(n):
            name = f"{group}_{i + 1:02d}.png"
            if (CAND / name).exists():
                continue
            seed = SEED_BASE + 100 * gi + i
            prompt = f"{variants[i % len(variants)]}, {STYLE}"
            t = time.time()
            image = pipe(prompt, negative_prompt=NEGATIVE, width=WIDTH, height=HEIGHT,
                         num_inference_steps=STEPS, guidance_scale=GUIDANCE,
                         generator=torch.Generator("cuda").manual_seed(seed)).images[0]
            image.save(CAND / name)
            rows[name] = dict(file=name, group=group, model=model_id + " (DPM++ 2M Karras)", seed=seed, steps=STEPS,
                              guidance=GUIDANCE, width=WIDTH, height=HEIGHT, prompt=prompt, negative_prompt=NEGATIVE)
            with LOG.open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=FIELDS)
                w.writeheader()
                w.writerows(rows[k] for k in sorted(rows))
            print(f"{name} seed={seed} {time.time() - t:.1f}s", flush=True)


def select(model, rejects):
    CAND, _ = paths(model)
    rows = read_log(model)
    kept = sorted(n for n in rows if n not in rejects)
    per_group = {g: sum(n.startswith(g + "_") for n in kept) for g in PROMPTS}
    print("Giữ theo nhóm:", per_group, "| tổng giữ:", len(kept), "| loại:", len(rejects))
    bad = [g for g, c in per_group.items() if c < 4]
    if bad or not 20 <= len(kept) <= 30:
        raise SystemExit(f"Chưa đạt: mỗi nhóm >= 4 (thiếu {bad}) và tổng 20–30 (đang {len(kept)})")
    out = ROOT / "ai_images"
    out.mkdir(exist_ok=True)
    for old in out.glob("g[1-5]_*.png"):
        old.unlink()
    for n in kept:
        shutil.copy(CAND / n, out / n)
    with (out / "gen_log.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS + ["kept", "reject_reason"])
        w.writeheader()
        for n in sorted(rows):
            w.writerow({**rows[n], "kept": n not in rejects, "reject_reason": rejects.get(n, "")})
    print("Đã chép", len(kept), "ảnh vào", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", choices=MODELS, default="rv51")
    ap.add_argument("--n", type=int, default=7, help="số ảnh ứng viên mỗi nhóm")
    ap.add_argument("--groups", nargs="*", help="chỉ sinh các nhóm này, vd: g1 g4")
    ap.add_argument("--select", action="store_true", help="chép ảnh giữ lại sang ai_images/")
    ap.add_argument("--reject", nargs="*", default=[], help='tên_ảnh:"lý do"')
    a = ap.parse_args()
    if a.select:
        select(a.model, dict(r.split(":", 1) if ":" in r else (r, "") for r in a.reject))
    else:
        generate(a.model, a.n, a.groups)
