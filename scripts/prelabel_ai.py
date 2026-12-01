"""Gán nhãn trước (pre-label) ảnh trong ai_images/ bằng Faster R-CNN v2 (COCO, torchvision).

Ghi ra out/prelabels.xml đúng định dạng của label_ai.py, mọi box có source=auto.
Sau đó mở:  python scripts/label_ai.py --resume out/prelabels.xml
rồi rà, sửa từng box, bấm "Tải XML" và lưu thành ai_images/boxes.xml.
"""
import argparse
from pathlib import Path
import sys

import torch
from PIL import Image
from torchvision.models.detection import FasterRCNN_ResNet50_FPN_V2_Weights, fasterrcnn_resnet50_fpn_v2
from torchvision.ops import nms
from torchvision.transforms.functional import to_tensor

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import write_xml  # noqa: E402

# COCO id -> lớp bài lab. truck (8) gộp vào car theo GUIDE; motorcycle/bicycle bỏ.
COCO_TO_ROAD = {1: "person", 3: "car", 8: "car", 6: "bus"}

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--score", type=float, default=0.5, help="ngưỡng điểm tin cậy")
ap.add_argument("--min-size", type=int, default=20, help="bỏ box có cạnh nhỏ hơn (px)")
ap.add_argument("--out", type=Path, default=ROOT / "out" / "prelabels.xml")
args = ap.parse_args()


def iou(a, b):
    ix = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / union if union else 0.0


def drop_obvious(rows, w, h):
    """Bỏ lỗi hiển nhiên: box gần cả khung hình, capô/taplô xe mình, car trùng bus."""
    out = []
    for r in rows:
        x1, y1, x2, y2 = r["bounds"]
        if (x2 - x1) > 0.6 * w and (y2 - y1) > 0.6 * h:
            continue  # gần như cả khung hình
        if r["label"] == "car" and y2 >= h - 2 and (x2 - x1) > 0.35 * w:
            continue  # nắp capô / taplô của chính xe gắn camera
        out.append(r)
    buses = [r["bounds"] for r in out if r["label"] == "bus"]
    return [r for r in out if not (r["label"] == "car" and any(iou(r["bounds"], b) > 0.6 for b in buses))]

device = "cuda" if torch.cuda.is_available() else "cpu"
model = fasterrcnn_resnet50_fpn_v2(weights=FasterRCNN_ResNet50_FPN_V2_Weights.COCO_V1).eval().to(device)

images, found = {}, {}
for path in sorted((ROOT / "ai_images").iterdir()):
    if path.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"):
        continue
    image = Image.open(path).convert("RGB")
    w, h = image.size
    images[path.name] = (w, h)
    with torch.no_grad():
        pred = model([to_tensor(image).to(device)])[0]
    keep = [i for i, (lab, s) in enumerate(zip(pred["labels"].tolist(), pred["scores"].tolist()))
            if lab in COCO_TO_ROAD and s >= args.score]
    boxes = pred["boxes"][keep].cpu()
    scores = pred["scores"][keep].cpu()
    names = [COCO_TO_ROAD[pred["labels"][i].item()] for i in keep]
    # car và truck có thể trùng một vật -> NMS lại theo lớp đã gộp
    rows = []
    for cls in sorted(set(names)):
        idx = [i for i, n in enumerate(names) if n == cls]
        for j in nms(boxes[idx], scores[idx], 0.6).tolist():
            x1, y1, x2, y2 = boxes[idx][j].tolist()
            x1, y1, x2, y2 = max(0.0, x1), max(0.0, y1), min(float(w), x2), min(float(h), y2)
            if x2 - x1 < args.min_size or y2 - y1 < args.min_size:
                continue
            rows.append({"label": cls, "bounds": [round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1)],
                         "occluded": "0", "attributes": {"source": "auto", "truncated": "false"}})
    rows = drop_obvious(rows, w, h)
    found[path.name] = rows
    counts = {c: sum(r["label"] == c for r in rows) for c in ("person", "car", "bus")}
    print(f"{path.name}: {counts}")

args.out.parent.mkdir(exist_ok=True)
write_xml(args.out, "Day17-ai-images", images, found)
print(f"{sum(map(len, found.values()))} box / {len(images)} ảnh -> {args.out}")
