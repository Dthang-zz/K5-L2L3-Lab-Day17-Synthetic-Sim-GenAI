# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Ngã tư ban đêm, có đèn đường. Mặt đường chỉ hơi bóng, không thấy hạt mưa nên chưa giống "mưa 42". Bus nằm ngang đường nhưng chỉ cách khoảng 5,8 m (rộng 579 px, FOV 90°), gần hơn yêu cầu 10–12 m. Người chính đi ngang giữa thân xe, nhìn rõ. Không thấy xe con phía trước vì bị bus che hết.
- Nhận xét nhãn: Box và mask của bus, person sát vật. `objects.json` còn 3 person và 11 car có bbox `null` (bị che hoàn toàn), khi xuất nhãn không được biến thành box.
- Cần cải thiện kịch bản: Đặt bus cách 10–12 m đúng kịch bản. Tăng `precipitation_deposits` và `wetness` để thấy được mưa.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Bus đỗ chéo, đầu xe gần đâm vào tường kè. Cây trên vỉa hè xuyên qua thân xe (lỗi clipping), trông không thật. Bus rất gần (khoảng 5,1 m). Người đứng sát bánh trước. Vũng nước phản chiếu đèn nên thấy được đường ướt.
- Nhận xét nhãn: Bus vis 0.94 do tán cây đè lên mask, box vẫn bao cả phần thân bị cây che nên chấp nhận được. Box person sát. Có 10 person và 29 car `null`.
- Cần cải thiện kịch bản: Kiểm tra va chạm khi spawn, không đặt bus trùng cây hoặc tường. Chọn điểm spawn có lòng đường rộng.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Đường thẳng, có nhà và đèn tín hiệu ở xa. Người đi ngang giữa bus. Đường ướt nhẹ nhưng không có mưa rơi, không thấy sương. Không có xe nào khác hiện ra.
- Nhận xét nhãn: Nhãn bus và person đủ, sát vật. Frame này không có vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Frame quá "sạch" so với yêu cầu 40 xe. Nên đặt xe con lệch làn trước bus để nhìn thấy được, và cho xe chạy ngược chiều.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Cây trên vỉa hè trái che đuôi bus. Người đứng sát gốc cây, chìm trong bóng tối, khó thấy. Có xe đỏ đỗ phía sau bên phải. Bus gần như nằm trên vỉa hè.
- Nhận xét nhãn: Bus vis 0.93 đúng (thân cây che một phần). Person vis 1.00 nhưng thực tế gần như không thấy: visibility chỉ đo che khuất hình học, không phản ánh độ sáng. Car #16 sát.
- Cần cải thiện kịch bản: Giữ làm ca khó (người tối cạnh vật cản), thêm frame có đèn pha chiếu vào người. Đặt bus trên lòng đường, không lấn vỉa hè.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Bus đỗ trên vỉa hè lát gạch, bánh trước lơ lửng ở mép vỉa (không thật). Bus chiếm gần hết khung hình (khoảng 4,7 m). Người ở giữa đường, rõ. Mặt đường gần như khô.
- Nhận xét nhãn: Car #4 chỉ là một dải 77×5 px dưới gầm bus, vis 0.01, nên lọc. Bus và person sát. Vật đỏ phía sau là ki-ốt, không phải xe, nên không thiếu nhãn.
- Cần cải thiện kịch bản: Ràng buộc chỉ spawn bus trên làn xe chạy và lùi ra 10–12 m. Tăng `wetness`.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Đường trống, nhà dân hai bên. Người đi ở phía đầu xe, rõ. Đường ướt nhẹ, không có mưa rơi. Ngoài bus không có xe nào.
- Nhận xét nhãn: Bus và person sát, không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm người thứ hai hoặc trẻ em, đa dạng trang phục. Cả lô dùng cùng một mẫu người đi bộ (nam, đồ nâu).

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Có xe con màu đen đỗ bên trái, một trong số ít frame có xe khác nhìn rõ. Đèn đỏ phản chiếu trên đường ướt. Người đi trước bánh sau.
- Nhận xét nhãn: Car #12 sát (vis 0.94). Car #7 82×18 px dưới gầm bus, vis 0.18, nên lọc (visibility < 0.3).
- Cần cải thiện kịch bản: Giữ. Thêm xe đang chạy trong làn để có ca xe và người che nhau.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Trong hầm có đèn huỳnh quang. Bus nằm ngang trong hầm, đầu xe chạm tường (bất hợp lý). Người đứng cạnh trụ bê tông bên trái. Mặt đường ướt rõ nhưng trong hầm thì không thể có mưa.
- Nhận xét nhãn: Car #2 38×9 px, vis 0.03, nên lọc. Bus và person sát.
- Cần cải thiện kịch bản: Bỏ các điểm spawn trong hầm hoặc gầm cầu khỏi kịch bản mưa, hoặc tách thành kịch bản riêng "ánh sáng nhân tạo".

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Ngã ba, có toà nhà sáng đèn. Bus nằm ngang, người đi trước bánh sau. Đường ướt nhẹ, không có mưa rơi.
- Nhận xét nhãn: Box bus bao cả gương chiếu hậu (đúng phần nhìn thấy). Person sát.
- Cần cải thiện kịch bản: Đa dạng hướng đi của người (phải sang trái, đi chéo, chạy). Hiện tại người luôn đi ngang trước bus theo cùng một kiểu.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đoạn đường cong, bus đè lên mép cỏ và vỉa hè, đuôi lệch khỏi lòng đường. Người đứng che bánh trước. Có bóng bus đổ trên mặt đường.
- Nhận xét nhãn: Mask bus khoét đúng phần người che (bus vis 0.98). Person sát.
- Cần cải thiện kịch bản: Không đặt bus vắt ngang khúc cua, hoặc xoay bus theo hướng làn.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường thẳng, nhà gạch và cây thu. Người đi giữa đường. Mặt đường gần như khô, không thấy dấu hiệu mưa.
- Nhận xét nhãn: Đủ nhãn, sát vật.
- Cần cải thiện kịch bản: Frame này lệch kịch bản mưa nhiều nhất: tăng `precipitation` lên khoảng 70–80 và `wetness` lên khoảng 80.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Bus rất gần (khoảng 4,9 m), chiếm khoảng 70% chiều ngang. Người che bánh trước. Nền là chung cư.
- Nhận xét nhãn: Person sát, mask bus khoét đúng chỗ bị che. Có 13 person và 21 car `null`.
- Cần cải thiện kịch bản: Khoảng cách bus nên random trong 8–15 m thay vì luôn sát camera.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đèn chiếu lên tường tạo đốm lóa trắng bên phải. Bus nằm ngang, có một xe nhỏ khuất sau bus bên trái.
- Nhận xét nhãn: Car #17 23×29 px, vis 0.27: ở ngưỡng, có thể giữ làm ca bị che. Car #2 80×6 px, vis 0.03, nên lọc.
- Cần cải thiện kịch bản: Giữ làm ca bị lóa. Thêm frame có đèn pha xe ngược chiều chiếu vào camera.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Xe thể thao đỏ đỗ sau bus bên phải. Người đi ở giữa. Có cột đèn bên trái.
- Nhận xét nhãn: Car #14 sát (vis 0.97), đủ nhãn.
- Cần cải thiện kịch bản: Frame tốt. Nên có nhiều xe như thế này hơn để đạt mật độ yêu cầu.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Bus ép sát tường kè đá, đầu xe gần chạm tường. Người ở trước bánh trước, sát tường, khá tối.
- Nhận xét nhãn: Person sát. Frame này có số car `null` nhiều nhất lô (30).
- Cần cải thiện kịch bản: Tránh spawn sát tường. Đưa người ra giữa làn hoặc cho người vừa ló ra từ đầu xe.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Có người thứ hai (nữ, áo xanh) đứng trên vỉa hè phải, frame hiếm có 2 người nhìn rõ. Bus nằm ngang, phía sau có vườn cây.
- Nhận xét nhãn: Person #3 và #7 đều sát, đủ nhãn.
- Cần cải thiện kịch bản: Nên lấy frame này làm chuẩn: mỗi frame 2–5 người, có người đang chờ qua đường.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Bus gần (khoảng 4,9 m). Người đi trước bánh sau. Phía sau là tường gạch. Đường hơi ướt.
- Nhận xét nhãn: Nhãn đủ, sát vật.
- Cần cải thiện kịch bản: Bố cục gần trùng ảnh 01 và 11. Nên giãn khoảng cách giữa các lần chụp để bớt frame lặp.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Bus gần nhất lô (khoảng 4,6 m, rộng 726 px). Người đi ngang giữa đường. Có vạch mũi tên quay đầu trên mặt đường.
- Nhận xét nhãn: Nhãn đủ, sát vật.
- Cần cải thiện kịch bản: Lùi bus ra 10–12 m. Ở khoảng cách này người cao hơn 160 px, toàn ca dễ.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có đèn tín hiệu, nhà gạch sáng đèn. Người ở giữa, dáng mảnh.
- Nhận xét nhãn: Box person hẹp (27×126 px) nhưng vẫn sát.
- Cần cải thiện kịch bản: Bối cảnh ngã tư phù hợp. Thêm vạch qua đường và xe đang chờ đèn.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới gầm cầu cạn có trụ bê tông. Đầu bus chạm trụ. Người đứng trước bánh trước.
- Nhận xét nhãn: Nhãn đủ, sát vật.
- Cần cải thiện kịch bản: Không đặt bus chạm vật cố định. Ở gầm cầu có thể thử mưa tạt từ hai bên.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Xe đen bật đèn pha phía sau bên trái. Người đi trước bánh sau, che một phần xe đen.
- Nhận xét nhãn: Car #4 sát (vis 0.58). Car #2 chỉ 6×2 px, nên lọc ngay.
- Cần cải thiện kịch bản: Giữ, đây là ca người và xe che nhau tốt.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm, trụ bê tông bên trái che đuôi bus (vis 0.86). Người đứng trước bánh trước.
- Nhận xét nhãn: Box bus chỉ bao phần thấy được bên phải trụ, đúng quy ước. Person sát.
- Cần cải thiện kịch bản: Giống ảnh 08: tách cảnh trong hầm khỏi kịch bản mưa.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Nền là nhà kho/garage và ghế băng. Đầu bus lấn lên vỉa hè phải. Người đi giữa.
- Nhận xét nhãn: Nhãn đủ, sát vật.
- Cần cải thiện kịch bản: Ràng buộc bus nằm trọn trên lòng đường.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Gầm cầu tối, trụ lớn che giữa thân bus (vis 0.66). Người đứng sát chân trụ trong bóng tối, gần như không nhìn thấy.
- Nhận xét nhãn: Person vis 1.00 nhưng gần như vô hình: đúng về hình học nhưng mô hình rất khó học. Nên gắn cờ "low-light" hoặc cân nhắc lọc.
- Cần cải thiện kịch bản: Ca bị trụ che rất tốt, nhưng cần chiếu sáng người. Thêm biến thể người ló nửa thân sau trụ.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Frame duy nhất có vạch qua đường (zebra), đúng ngữ cảnh người băng qua. Ảnh rất tối. Có xe xanh sau bus bên phải.
- Nhận xét nhãn: Car #6 sát (vis 0.46). Car #2 3×3 px, nên lọc.
- Cần cải thiện kịch bản: Đặt người đi trên vạch qua đường ở nhiều frame hơn.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Gầm cầu cạn có đèn vàng. Bus nằm ngang, người đi trước bánh sau. Đường ướt có vệt nước.
- Nhận xét nhãn: Car #4 chỉ 9×4 px (xe ở xa), dù vis 1.00 vẫn nhỏ hơn 20 px nên lọc.
- Cần cải thiện kịch bản: Thêm xe chạy gần hơn để có xe nhìn rõ.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Bức tường tối bên trái che đuôi bus (vis 0.80). Người đứng ở mép tường trong bóng tối, khó thấy. Đèn xe phản chiếu trên đường.
- Nhận xét nhãn: Person vis 1.00 nhưng rất tối, box vẫn sát. Mask bus khoét đúng phần tường che.
- Cần cải thiện kịch bản: Giống ảnh 24: giữ làm ca khó và thêm nguồn sáng hoặc người ló ra từ sau tường.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Có người thứ hai (áo kẻ) đứng trên vỉa hè phải. Người chính đứng sát đầu xe.
- Nhận xét nhãn: Person #29 (40×92 px) sát, đủ nhãn.
- Cần cải thiện kịch bản: Frame tốt, đa dạng người. Nên cho người phụ đi xuống lòng đường.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư có cột đèn. Bus nằm ngang, có bóng đổ. Người đi giữa.
- Nhận xét nhãn: Nhãn đủ, sát vật.
- Cần cải thiện kịch bản: Bố cục lặp. Thay đổi góc đặt bus (chéo 30–60°) để đa dạng.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Tường kè đá có đốm sáng lóa. Bus sát tường. Người đi trước bánh trước.
- Nhận xét nhãn: Car #2 81×11 px, vis 0.09, nên lọc.
- Cần cải thiện kịch bản: Tránh đặt bus sát tường, đa dạng bối cảnh nền.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Bố cục gần như giống hệt nhau, bus quá gần.** Cả 30/30 ảnh đều là cùng một chiếc Rosa nằm vuông góc 90°, đầu xe quay sang phải, ở giữa khung hình. Bus chỉ cách khoảng 4,6–7 m (ước từ bề rộng box và FOV 90°) chứ không phải 10–12 m. Người chính luôn là cùng một mẫu người (nam, đồ nâu) đi ngang trước bus. Dữ liệu lặp như vậy khiến model dễ học thuộc.
  2. **Không thấy mưa và sương.** Không frame nào có hạt mưa hay giọt nước trên ống kính. Chỉ một số frame có mặt đường ướt phản chiếu, ảnh 05 và 11 gần như khô. Sương 12 không nhận ra được.
  3. **Đặt vật không thật.** Bus lấn lên vỉa hè (04, 05, 10, 23), xuyên qua cây (02), chạm tường hoặc trụ (02, 08, 15, 20, 30), và nằm ngang trong hầm (08, 22, 24). Xe con "phía trước" (car #2) luôn bị bus che gần hết, chỉ còn một dải vài pixel.
- Tình huống còn thiếu:
  - Người **bị che một phần** sau bus: person #3 có vis 1.00 ở cả 30 ảnh, còn người "khuất sau bus" thì bị che 100% (bbox `null`). Không có ca ló ra nửa người, là ca nguy hiểm nhất.
  - Trẻ em, nhóm người, người cầm ô hoặc mặc áo mưa. Chỉ có ảnh 16 và 28 là có người thứ hai.
  - Giao thông thật: chỉ khoảng 6/30 ảnh có xe con nhìn rõ (04, 07, 13, 14, 21, 25), dù yêu cầu tối đa 40 xe. Không có xe đang chạy, đèn pha ngược chiều, hay xe máy.
  - Mưa lớn, mưa nhìn thấy được, giọt nước trên kính, sương dày. Bus đặt chéo hoặc đang chạy, nhiều mẫu bus khác nhau, bối cảnh ngoài Town03.
- Nhãn cần xử lý trước khi dùng: lọc các box dải mỏng có vis < 0.3 (05, 07, 08, 13, 21, 25, 30) và box nhỏ hơn 20 px (21, 25, 26). Bỏ các đối tượng có bbox `null`. Gắn cờ "low-light" cho ảnh mà người vis 1.00 nhưng gần như không thấy (04, 24, 27), vì visibility chỉ đo che khuất hình học.
- Đề xuất kịch bản cho lần chạy sau:

  | Tham số | Hiện tại | Đề xuất |
  |---|---|---|
  | Khoảng cách bus | thực tế khoảng 4,6–7 m | random 8–15 m, đúng 10–12 m ở một nửa số frame |
  | Góc bus | luôn 90°, đầu xe bên phải | 60–120°, cả hai chiều; thêm bus đang chạy chậm |
  | Vị trí spawn | có vỉa hè, hầm, sát tường | chỉ trên làn xe chạy, có kiểm tra va chạm, bỏ hầm và gầm cầu cho kịch bản mưa |
  | Mưa | `precipitation` 42, gần như không thấy | 60–90, `precipitation_deposits` 50–80, `wetness` 70–100, thêm giọt nước trên lens |
  | Sương | 12 | random 0–40 |
  | Người đi bộ | 1 mẫu, luôn thấy rõ | 2–5 người, nhiều blueprint (trẻ em, người cầm ô), có người ló 30–70% từ sau đầu hoặc đuôi bus |
  | Xe khác | car #2 bị bus che hết | đặt xe con lệch làn để nhìn thấy 50–100%, xe chạy ngược chiều bật đèn pha, xe máy |
  | Bản đồ | Town03 | thêm Town05, Town10HD, nhiều seed hoặc điểm spawn để nền bớt lặp |
  | Lấy mẫu | frame gần trùng (01, 11, 17) | giãn thời gian giữa các frame, loại ảnh trùng theo độ tương đồng | 
