# P1-03 — 4 ca kiểm thử bản đồ, hồ sơ và GPS

- Phụ trách: Trịnh Tuấn Phong (QC). Kiểm gói: Tào Quang Vinh. Bên nhận: Sơn, Bách.
- Ngày soạn: 02/01/2027. Mã liên quan: M1, M3, G1.
- Trạng thái: **Đã soạn, chưa chạy. Không phải kết quả nghiệm thu.**
- Căn cứ: [hợp đồng P1](../contracts/p1.md), [bàn giao P1](../pm/khoi-dong.md), [điều kiện kiểm tra](../pm/kiem-tra.md).

## Chuẩn bị chung

1. Ghi URL, commit, thiết bị, trình duyệt và giờ chạy.
2. Chạy trên mobile (360 × 800 hoặc điện thoại thật), lặp lại trên desktop 1366 × 768.
3. Có đủ D01, D02, H01. Dữ liệu mẫu phải hiện nhãn "Mô phỏng"; kết quả trên mẫu không tính vào nghiệm thu.
4. Ảnh chụp không để lộ vị trí thật của người kiểm.

## P1-03-M1-01 — Bản đồ và danh sách mở cùng một hồ sơ

- **Điều kiện:** trang đã tải xong, không có bộ lọc.
- **Bước chạy:**
  1. Chạm điểm D01 trên bản đồ, ghi ID và tên trong chi tiết, rồi đóng.
  2. Chọn D01 trong danh sách, ghi ID và tên.
  3. Lặp lại với D02 và H01.
- **Mong đợi:** với mỗi hồ sơ, điểm trên bản đồ, danh sách và chi tiết cùng ID và tên. Không mở nhầm hồ sơ, không có điểm trùng.
- **Bằng chứng:** ảnh chi tiết của 3 hồ sơ, mở từ bản đồ và từ danh sách.

## P1-03-M1-02 — Đóng hồ sơ vẫn giữ vị trí và mức zoom

- **Điều kiện:** như M1-01.
- **Bước chạy:**
  1. Phóng to 2 mức và kéo bản đồ lệch khỏi vị trí ban đầu, vẫn thấy điểm D01. Chụp ảnh.
  2. Chạm D01 để mở chi tiết, rồi bấm "Đóng".
  3. Chụp ảnh và so với bước 1.
- **Mong đợi:** mức zoom và tâm bản đồ giữ nguyên. Danh sách hiện lại. Dòng ghi công OpenStreetMap vẫn đọc được.
- **Bằng chứng:** ảnh trước và sau, hoặc video ngắn.

## P1-03-M3-01 — Hồ sơ D02 hiện đúng ảnh, nguồn và trạng thái thiếu

- **Điều kiện:** lần A dùng hồ sơ D02 thật đã được duyệt; lần B dùng mẫu D02 có `media`, `sources`, `reviews` đều rỗng.
- **Bước chạy:**
  1. Lần A: mở D02, xem ảnh và ghi công, mở từng nguồn, xem phần nhận xét.
  2. Lần B: mở D02 và xem cùng các phần đó.
- **Mong đợi:**
  - Lần A: đúng ảnh chùa Thiên Mụ, có tác giả "CEphoto, Uwe Aranas" và giấy phép CC BY-SA 3.0. Nguồn mở được. Chưa có nhận xét thì báo rõ.
  - Lần B: báo chưa có ảnh, nguồn và nhận xét. Không có khung ảnh vỡ.
  - Cả hai lần không tự sinh điểm sao hoặc nhận xét.
- **Bằng chứng:** ảnh hai lần chạy và ảnh trang nguồn đã mở.

## P1-03-G1-01 — Không tự xin GPS, từ chối vẫn dùng được

- **Điều kiện:** quyền vị trí của trang đã đặt lại về "Hỏi". Dùng HTTPS hoặc localhost.
- **Bước chạy:**
  1. Mở trang, chờ 10 giây, kéo bản đồ và mở D01. Không bấm nút vị trí.
  2. Bấm "Vị trí của tôi", rồi chọn từ chối khi trình duyệt hỏi.
  3. Kéo, phóng to bản đồ và mở D02.
- **Mong đợi:**
  - Bước 1 không có hộp xin quyền.
  - Hộp xin quyền chỉ hiện sau khi bấm nút.
  - Sau khi từ chối, ứng dụng báo rõ, không hỏi lặp lại; bản đồ, danh sách và hồ sơ vẫn dùng được. Không hiện vị trí giả.
- **Bằng chứng:** ảnh sau bước 1, ảnh hộp xin quyền và ảnh bản đồ sau khi từ chối.

## Lưu ý trước khi chạy

Đọc mã nhánh `son/s1`, commit `90331e9`, chưa chạy ứng dụng:

- Nút "Vị trí của tôi" mới hiện thông báo, chưa gọi GPS. G1-01 chỉ chạy được bước 1; bước 2–3 chờ Sơn hoàn thiện luồng GPS.
- Màn chi tiết chưa hiển thị ảnh và ghi công, mới hiện số lượng nguồn. Lần A của M3-01 cần màn hồ sơ của Tú và dữ liệu đã duyệt.

Đây là phần chưa làm tới theo kế hoạch, chưa ghi là lỗi.

## Kết quả

| Mã ca | Commit / thiết bị | Thực tế | Kết luận | Bằng chứng / mã lỗi |
|---|---|---|---|---|
| P1-03-M1-01 | — | — | Chưa chạy | — |
| P1-03-M1-02 | — | — | Chưa chạy | — |
| P1-03-M3-01 | — | — | Chưa chạy | — |
| P1-03-G1-01 | — | — | Chưa chạy | — |
