# Ảnh sinh bằng AI

- **Model / công cụ:** Realistic Vision V5.1 (`SG161222/Realistic_Vision_V5.1_noVAE`, fine-tune của Stable Diffusion 1.5, giấy phép CreativeML OpenRAIL-M) + VAE `stabilityai/sd-vae-ft-mse`, chạy bằng `diffusers` trên GPU RTX 3050 Laptop 4 GB. Đối chứng: Stable Diffusion 1.5 gốc (`stable-diffusion-v1-5/stable-diffusion-v1-5`).
- **Prompt:** xem bảng [Prompt đã dùng](#prompt-đã-dùng); log đầy đủ từng ảnh (prompt, seed, tham số, giữ/loại, lý do) ở [`ai_images/gen_log.csv`](../ai_images/gen_log.csv).
- **Số ảnh sinh ra:** 84 (35 SD 1.5 + 49 Realistic Vision)      **Số ảnh giữ lại:** 25 (đều từ Realistic Vision; loại 24 ảnh Realistic Vision + toàn bộ 35 ảnh SD 1.5)
- **Lỗi thường gặp ở ảnh AI:** mất chủ thể chính (có xe buýt mà không có trẻ em hoặc ngược lại), tự chuyển sang góc nhìn từ trên cao khi prompt "đông đúc", viền cửa sổ/khung lạ, người đi dọc đường thay vì băng qua, "ngõ hẹp" thành phố rộng. Chi tiết ở [Lỗi thường gặp](#lỗi-thường-gặp).
- **So với ảnh CARLA:** AI hơn ở độ chân thực và bối cảnh Việt Nam; kém ở khả năng điều khiển kịch bản, tính lặp lại và không có nhãn tự động. Chi tiết ở [So với ảnh CARLA](#so-với-ảnh-carla).

## Cách sinh

| Tham số | Giá trị |
|---|---|
| Kích thước | 768×432 (16:9, cùng tỉ lệ với 960×540 của CARLA) |
| Scheduler | DPM++ 2M Karras, 30 bước, CFG 6.0, fp16 |
| Seed | cố định: `1700 + 100·số_nhóm + thứ_tự` (G1 bắt đầu 1800, G2 1900, …) → chạy lại ra đúng ảnh |
| Đuôi prompt chung | `dashcam photo from inside a car, eye level, wide angle, RAW photo, photorealistic, natural colors, sharp focus` |
| Negative prompt | `cartoon, illustration, anime, painting, 3d render, cgi, drawing, deformed, distorted, disfigured, bad anatomy, extra limbs, extra legs, floating person, mutated hands, fused bodies, deformed car, extra wheels, motion blur, bokeh, long exposure, light trails, blurry, lowres, text, watermark, logo, aerial view, top-down view, drone shot` |
| Script | `scripts/gen_ai_local.py` (chạy trên máy), `scripts/make_ai_images.ipynb` (bản Colab) |

Quá trình:

1. **Lần 1 – SD 1.5 gốc, prompt theo gợi ý của đề** (kiểu ảnh "dashcam…" đặt trước chủ thể), 7 ảnh/nhóm = 35 ảnh. Cảnh đường phố đẹp nhưng G1 không có ảnh nào vừa có trẻ em vừa có xe buýt, G2 không có người đi bộ nào (chỉ vệt đèn nhòe), G4 hầu như không có người → **loại cả 35**, giữ trong `out/candidates_sd15/` để đối chứng.
2. **Lần 2 – Realistic Vision V5.1, đưa chủ thể lên đầu prompt** (CLIP chú ý phần đầu prompt nhiều hơn), thêm `motion blur, bokeh, light trails, aerial view` vào negative. 7 ảnh/nhóm = 35 ảnh. G2, G3, G4 đạt; G1 chỉ 2/7; G5 gần hết là góc nhìn từ trên cao.
3. **Lần 3 – sửa prompt G1 và G5**: G1 nói rõ xe buýt đỗ ngay phía trước và trẻ ló ra từ đầu/đuôi xe; G5 thêm `view from the driver seat at ground level`, `eye level view from behind the windshield`. Sinh thêm 7 ảnh mỗi nhóm (g1_08–14, g5_08–14).

## Prompt đã dùng

Mỗi nhóm xoay vòng 4 biến thể (ảnh thứ *i* dùng biến thể *i mod 4*), sau phần chủ thể là đuôi prompt chung ở trên. Cột "Giữ" là số thứ tự ảnh được giữ.

| Nhóm | Prompt (phần chủ thể) | Sinh | Giữ |
|---|---|---:|---|
| G1 (lần 2) | a young Vietnamese child walking out from behind a parked bus onto the road, bus parked on the right side of a residential street in Vietnam, daytime | 2 | – |
| G1 (lần 2) | a schoolgirl in white school uniform stepping into the street from behind the front of a stopped yellow school bus, Vietnamese neighborhood, afternoon | 2 | – |
| G1 (lần 2) | a small boy running across the road in front of a parked city bus, cars parked along the curb, Vietnamese residential street, daylight | 2 | 03, 07 |
| G1 (lần 2) | a child half hidden behind a parked white minibus, stepping into the lane, narrow Vietnamese street with houses, morning | 1 | – |
| G1 (lần 3) | a parked bus close ahead on the right side of the road, a young Vietnamese child stepping out from in front of the bus into the lane, residential street in Vietnam, daytime | 2 | – |
| G1 (lần 3) | a stopped yellow school bus at the curb ahead, a little girl with a backpack walking out from behind the bus onto the road, Vietnamese street, afternoon | 2 | 14 |
| G1 (lần 3) | a large city bus parked at a bus stop ahead, a small boy running out from behind the bus across the road, Vietnamese town street, overcast day | 1 | – |
| G1 (lần 3) | a white minibus parked ahead on the left, a child emerging from behind the rear of the bus into the street, Vietnamese neighborhood, morning | 2 | 12 |
| G2 | a pedestrian holding an umbrella walking across the road at night in heavy rain, Hanoi street, wet asphalt with reflections, streetlights, car ahead | 2 | 05 |
| G2 | a person wearing a raincoat crossing the street in front of the car at night, heavy rain, Vietnamese city street, puddles, bus in the background | 2 | 02, 06 |
| G2 | two pedestrians crossing a zebra crossing at night in pouring rain, cars stopped, wet road reflecting streetlights, Hanoi | 2 | 03, 07 |
| G2 | a woman with umbrella crossing between parked cars at night, rainy Ho Chi Minh City street, raindrops on windshield, street lamps | 1 | 04 |
| G3 | people walking in a narrow alley lined with parked cars, Vietnamese tube houses, daytime | 2 | – |
| G3 | several pedestrians and a parked car and a small van in a narrow Hanoi alley, street vendors, morning light | 2 | 02, 06 |
| G3 | a group of people walking in the middle of a narrow residential lane in Vietnam, parked cars on one side, laundry hanging, sunny | 2 | 03, 07 |
| G3 | a parked car blocking half of a small alley, people standing and walking, Ho Chi Minh City alley, midday | 1 | 04 |
| G4 | a city bus and cars ahead on a road in dense fog, a pedestrian walking on the roadside, Vietnam, low visibility | 2 | 01, 05 |
| G4 | a coach bus ahead in thick morning fog, cars with headlights on, a person walking on the shoulder, Vietnamese highway | 2 | 02 |
| G4 | pedestrians crossing the street against strong backlight at sunset, sun glare, bus and cars ahead, Vietnamese city street | 2 | 03, 07 |
| G4 | a person walking at the roadside with low sun shining into the camera, lens flare, a car ahead, Vietnamese road at sunrise | 1 | – |
| G5 (lần 2) | crowded city street at rush hour with buses, many cars and pedestrians, Vietnam | 2 | – |
| G5 (lần 2) | evening rush hour traffic jam with a city bus, many cars, pedestrians on the sidewalk and crossing, Hanoi main road | 2 | 02 |
| G5 (lần 2) | buses and cars queued at an intersection, people crossing the street, Ho Chi Minh City at rush hour, late afternoon | 2 | – |
| G5 (lần 2) | dense traffic of cars and a bus, crowd of pedestrians waiting at a crosswalk, busy Vietnamese avenue at dusk | 1 | – |
| G5 (lần 3) | stuck in rush hour traffic behind a car, a city bus in the next lane, pedestrians crossing between cars, Hanoi street, view from the driver seat at ground level | 2 | 09 |
| G5 (lần 3) | rear of cars ahead in a traffic jam at rush hour, a bus on the right, people walking on the sidewalk, Vietnamese city street, eye level view from behind the windshield | 2 | 10, 14 |
| G5 (lần 3) | waiting at a red light at rush hour, cars stopped ahead, a bus crossing the intersection, pedestrians on the crosswalk, Ho Chi Minh City, ground level | 1 | – |
| G5 (lần 3) | slow evening rush hour traffic, a bus and several cars just ahead, crowd of pedestrians at the roadside, busy Vietnamese avenue at dusk, street level view | 2 | 08 |

Prompt lần 1 (SD 1.5) là prompt gợi ý trong `SCENARIO.md` cộng thêm biến thể, xem `scripts/make_ai_images.ipynb`.

## Ảnh giữ lại

| Nhóm | Sinh (Realistic Vision) | Giữ | Ảnh | Ghi chú |
|---|---:|---:|---|---|
| G1 Trẻ em sau xe buýt đỗ | 14 | 4 | g1_03, g1_07, g1_12, g1_14 | Chỉ vừa đủ tối thiểu; g1_12 là minibus (xe khách → `bus`) |
| G2 Đêm mưa, người qua đường | 7 | 6 | g2_02 – g2_07 | Mưa, ô, áo mưa, mặt đường phản chiếu rõ |
| G3 Ngõ ban ngày, nhiều người, xe đỗ | 7 | 5 | g3_02, 03, 04, 06, 07 | Nhiều người, có người đội nón lá, xe máy đỗ |
| G4 Sương mù / ngược sáng | 7 | 5 | g4_01, 02, 05 (sương); g4_03, 07 (ngược sáng) | Xe buýt mờ trong sương |
| G5 Giờ tan tầm | 14 | 5 | g5_02, 08, 09, 10, 14 | Chỉ g5_02 và g5_08 có xe buýt |
| **Tổng** | **49** | **25** | | Loại 24 |

Lý do loại (từng ảnh có trong `gen_log.csv`), gom lại:

| Lý do | Số ảnh |
|---|---:|
| Góc nhìn từ trên cao, không phải dashcam (G5) | 9 |
| Thiếu chủ thể của kịch bản G1 (có trẻ em mà không có xe buýt, hoặc ngược lại) | 7 |
| Không có người, hoặc người quá nhỏ và tối | 5 |
| Cận cảnh hoặc viền khung lạ, không phải góc dashcam | 2 |
| Sương quá dày, không nhận ra vật | 1 |

## Gán nhãn

- Lớp: `person`, `car` (gồm xe tải, van), `bus` (gồm xe khách, minibus). Không gán xe máy, xe đạp; người ngồi trên xe máy vẫn là `person`. Bỏ vật nhỏ hơn khoảng 20×20 px.
- **Gán nhãn trước** bằng Faster R-CNN ResNet50-FPN v2 (torchvision, trọng số COCO): ngưỡng điểm 0.5, COCO `truck` gộp vào `car`, NMS lại sau khi gộp, bỏ box < 20 px, tự loại box ôm gần cả khung hình, box nắp capô/taplô của chính xe gắn camera và box `car` trùng `bus` (IoU > 0.6). Kết quả nháp: 173 box / 25 ảnh (`scripts/prelabel_ai.py`).
- **Rà và sửa tay cả 25 ảnh** bằng `python scripts/label_ai.py --resume out/prelabels.xml`. So với 173 box nháp: giữ nguyên 166, chỉnh vị trí 1, **xoá 6** và **thêm 10**, không đổi lớp box nào.
  - Xoá 6 box sai: 2 box `bus` ở g2_04 (thực ra là ô tô sau người cầm ô), box `person` ở g4_01 (tài xế ngồi sau kính xe buýt), box `car` ôm nắp capô xe của chính mình ở g5_14, 1 box `car` ở g2_02 và 1 box `person` ở g2_05.
  - Thêm 10 người nhỏ bị detector bỏ sót: g2_05 (4), g4_07 (2), g5_02 (2), g5_08 (2).
  - Bật `occluded` cho 2 box.
  - Giữ 4 người ở xa có bề rộng 12–19 px nhưng cao 43–50 px (g2_05, g5_02 ×2, g5_08).
- File cuối: `ai_images/boxes.xml` có **177 box**: 74 `person`, 82 `car`, 21 `bus`, trung bình 7,1 box mỗi ảnh.
- Hạn chế: detector bắt khá tốt vật lớn và rõ (166/173 box giữ nguyên), nhưng bỏ sót người nhỏ trong đám đông và nhầm vật bị che thành `bus`. Mới bật `occluded` cho rất ít box, trong khi các ảnh G5 tắc đường có nhiều xe che nhau.

## Lỗi thường gặp

1. **Mất chủ thể, sai quan hệ giữa các vật.** Model vẽ được "trẻ em" và "xe buýt" riêng lẻ nhưng hiếm khi đúng quan hệ "ló ra từ sau xe buýt": chỉ 4/14 ảnh G1 đạt, và trong cả 4 ảnh trẻ em đã ra hẳn lòng đường cạnh xe buýt, chưa có ca khuất một nửa sau xe (ca khó nhất). SD 1.5 gốc: 0/7.
2. **Góc nhìn bị trôi.** Prompt "crowded street, rush hour" kéo model về kiểu ảnh stock chụp từ trên cao (9/14 ảnh G5), dù negative đã có `aerial view, top-down view`. Phải ghi rõ "view from the driver seat at ground level" mới ra góc dashcam.
3. **Hành động không đúng.** G2 yêu cầu "crossing the road" nhưng người chủ yếu đi dọc đường, quay lưng về camera.
4. **Bối cảnh lệch.** "Narrow alley" ra phố rộng hai làn; xe buýt hay mang kiểu dáng nước ngoài (xe buýt trường học vàng kiểu Mỹ ở g1_14); rất ít xe máy dù là đường Việt Nam.
5. **Lỗi hình học, chi tiết.** Viền cửa sổ/khung ảnh (g5_02 vẫn giữ vì nội dung tốt), kính xe méo, biển số và chữ trên biển hiệu vô nghĩa.
6. **SD 1.5 gốc (lần 1):** ảnh đêm nhòe vệt đèn như phơi sáng lâu, xe biến dạng, người lơ lửng.

## So với ảnh CARLA

| | Ảnh AI | Ảnh CARLA |
|---|---|---|
| Độ chân thực | Ánh sáng, mưa, sương, phản chiếu mặt đường giống ảnh chụp thật | Đồ hoạ game: cùng một mẫu bus và một mẫu người lặp ở 30/30 ảnh, mưa gần như không thấy (chỉ mặt đường hơi ướt), có lỗi đặt vật như bus xuyên cây hay lấn vỉa hè (xem `carla_review.md`) |
| Bối cảnh | Nhà ống, phố Việt Nam, người đội nón lá, mặc áo mưa, nền đa dạng | Một bản đồ Town03, không có bối cảnh Việt Nam, nền lặp lại giữa các frame |
| Điều khiển kịch bản | Kém: không đặt được khoảng cách xe buýt 10–12 m, vị trí người, mật độ; phải sinh dư rồi lọc (giữ 25/84) | Tốt: thời tiết, góc mặt trời, mật độ, vị trí actor đặt bằng tham số và tái lập bằng seed |
| Nhãn | Không có sẵn; phải gán (gán trước bằng detector rồi sửa tay), không có mask hay visibility | Box, instance/semantic mask và visibility sinh tự động, chính xác tới pixel |
| Ca hiếm, nguy hiểm | Khó ép ra (G1 chỉ đạt 4/14, chưa có ca khuất một nửa) | Dựng được đúng ca che khuất, kể cả người khuất hoàn toàn sau xe buýt |
| Tính nhất quán | Mỗi ảnh độc lập, không có chuỗi frame, hình học có thể sai | Chuỗi frame nhất quán, hình học đúng |

**Kết luận:** ảnh AI hợp để bổ sung **đa dạng bối cảnh, thời tiết và ánh sáng kiểu Việt Nam** mà lô CARLA thiếu, nhưng cần lọc kỹ và gán nhãn lại. Với ca hiếm cần đúng hình học (trẻ khuất sau xe buýt, khoảng cách cụ thể), CARLA vẫn đáng tin hơn. Hướng kết hợp: dùng CARLA cho ca che khuất có nhãn chính xác, dùng AI (hoặc img2img/ControlNet từ ảnh CARLA) để tăng độ chân thực và bối cảnh địa phương.
