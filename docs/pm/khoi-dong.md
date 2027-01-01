# P1-01 · Bàn giao ngày 02–03/01/2027

**Mục tiêu lúc 17:30 ngày 03/01** — Vinh mở bản thử trên điện thoại, xem D01, D02 và H01. Nhóm dữ liệu, API, giao diện và QC chứng minh cùng dùng D01. Tú kiểm đầu ra của Vinh.

## Quyết định chuẩn bị ngày 01/01

- Giữ nguyên 14 mã, 11 người, 55 gói và hạn dự án 02/02 theo [kế hoạch gốc](../../tongthe.md). Lịch trình chỉ trong D01. GPS là tùy chọn. Bản thử 12/01 là demo nội bộ.
- Dùng [mẫu P1](../../tests/fixtures/p1.json) khi chờ tích hợp. Mẫu không được tính vào nghiệm thu. Khóa liên kết là ID, kể cả khi hai điểm trùng tọa độ.
- Tiến độ nhập một lần tại tab TV. Cột O/P lưu hai minh chứng, H/K báo trở ngại, S do người kiểm điền. [Việc bổ sung](https://docs.google.com/spreadsheets/d/1e-GgB4T8h6Bpwy0360ErDuLeQcyd541ns126O8okyFs/edit#gid=17012027) dành cho việc con. Không cộng lại giờ hay %.
- Dùng nhánh ngắn từ main theo mẫu `feat/P1-06-map`. PR bắt đầu bằng mã gói, ghi cách kiểm lại. Báo cho người kiểm gói ở bảng dưới. Người nghiệm thu tính năng có thể khác.
- Đề xuất React + TypeScript, Leaflet, FastAPI và PostgreSQL. Bách xác nhận công nghệ, lệnh chạy sạch và cấu hình trước 11:30 ngày 02/01. Hoàng Minh đề xuất phương án tìm nguồn trước P3. Chưa buộc nhóm cài dịch vụ AI để mở bản mẫu.

## Việc cần xác nhận khi mở sprint

| Mốc giờ Việt Nam | Chủ trì | Quyết định và bằng chứng cần có |
|---|---|---|
| 02/01 08:30 | Vinh | Từng người xác nhận quyền repo, quyền sửa tab TV và khả năng làm 02, 03, 09/01. Nghỉ dự kiến 01 và 10/01. Ghi trường hợp thiếu người vào Vướng mắc. |
| 02/01 09:00 | Vinh và Tú | Đối chiếu ma trận dưới với SRS. Ghi thay đổi, người nhận và ảnh hưởng lịch vào PR. |
| 02/01 11:30 | Bách, Hải, Thư, Hoàng Minh | So ví dụ API với dữ liệu Công và Cao. Chốt tên trường, đơn vị, mã lỗi và người sửa nếu lệch. |
| 02/01 17:30 | Tú và Vinh | Chốt thay đổi SRS. Mỗi yêu cầu mới phải nêu mã bị ảnh hưởng, công dự kiến và việc sẽ lùi. |

## Bàn giao P1

Giờ ở cột 3 là mốc bàn giao đầu tiên ngày 02/01. Nộp minh chứng mỗi ngày trước 16:00, kiểm chéo trước 17:30. Ngày 03/01 ưu tiên mốc riêng trong bảng.

| Gói | Phụ trách | Giờ | Ngày 02/01 | Bên nhận | Ngày 03/01 | Kiểm gói |
|---|---|---|---|---|---|---|
| P1-01 | Tào Quang Vinh | 09:00 | Đối chiếu 14 mã, lịch và người kiểm. Ghi thay đổi phạm vi vào PR. | Tú và cả đội | Sơn, Bách và hai QC xác nhận cùng ID D01 trên bản thử. | Trần Minh Tú |
| P1-02 | Nguyễn Thành Công | 10:30 | Gửi D01 kèm nguồn, quyền ảnh, nhận xét rỗng và ID điểm dừng. | Bách, Sơn, Tú, Hoàng Minh | Nộp D01, D02 lúc 11:30. Sửa theo phản hồi của Thái Minh. | Lã Thái Minh |
| P1-03 | Trịnh Tuấn Phong | 16:00 | Giao 4 ca bản đồ, hồ sơ và GPS, ghi rõ kết quả mong đợi. | Sơn, Bách | Kiểm H01 trước 15:00. So 3 ID giữa danh sách và bản đồ. | Tào Quang Vinh |
| P1-04 | Trần Minh Tú | 16:00 | Giao luồng mobile và 4 trạng thái G4 để rà SRS lúc 17:30. | Vinh, Sơn | Bàn giao màn hình hồ sơ, lịch, lỗi dữ liệu và chuyển trạng thái. | Tào Quang Vinh |
| P1-05 | Lã Thái Minh | 16:00 | Đối chiếu kỳ H01, soạn ca tìm không dấu, sai kỳ và thiếu nguồn. | Cao, Hoàng Minh | Kiểm D01, D02 trước 15:00. Thử trùng ID và sai tọa độ. | Tào Quang Vinh |
| P1-06 | Đào Đức Sơn | 16:00 | Dựng bản đồ Huế, ghi công OSM, mở bảng kéo trên mobile. | Tú, Phong | Mở cả 3 hồ sơ, đóng giữ zoom và chưa tự hỏi GPS. | Trịnh Tuấn Phong |
| P1-07 | Đặng Khắc Hoàng Minh | 11:30 | Giao ví dụ lọc, tìm không dấu, trả lời có nguồn và thiếu nguồn. | Sơn, Hải, QC | Chạy bộ lọc trên 3 hồ sơ và hỏi D01 bằng dịch vụ giả lập. | Lã Thái Minh |
| P1-08 | Phùng Văn Thanh Cao | 10:30 | Gửi H01 có kỳ, hoạt động, ý nghĩa và trạng thái lịch năm. | Bách, Sơn, Tú, Hoàng Minh | Nộp H01 lúc 11:30, kèm nguồn và hai ví dụ theo chủ đề. | Trịnh Tuấn Phong |
| P1-09 | Đỗ Anh Thư | 11:30 | Thống nhất ID nút, cạnh, lối ra và bước với Hải. | Hải, QC | Giao tuyến mô phỏng 3 nút, tổng phút và ca không có lối ra. | Lã Thái Minh |
| P1-10 | Nguyễn Ngọc Bách | 11:30 | Công bố cách chạy, cấu hình mẫu, hợp đồng API và quy tắc GPS. | Cả đội | Nhập 3 hồ sơ đã kiểm. Giao URL, mã bản dựng và lệnh chạy. | Trần Thanh Hải |
| P1-11 | Trần Thanh Hải | 11:30 | Giao ví dụ phiên, bước hiện tại, lịch nháp và lỗi API. | Thư, Sơn, QC | Nối dữ liệu mẫu, kiểm tải, rỗng, lỗi và thử lại. | Trần Minh Tú |

## Ai kết luận từng tính năng

| Mã | Chức năng | Chủ trì | Nghiệm thu |
|---|---|---|---|
| M1 | Bản đồ di tích, đền, chùa và lễ hội | Sơn | Phong |
| M2 | Tìm theo khu vực, khoảng cách, loại hình, sở thích | Hoàng Minh | Thái Minh |
| M3 | Thông tin, ảnh, đánh giá và nguồn | Công | Phong |
| M4 | Tra lịch, hoạt động và ý nghĩa lễ hội | Cao | Thái Minh |
| G1 | Định vị có sự đồng ý | Sơn + Bách | Phong |
| G2 | Ước tính thời gian di chuyển và phần tăng thêm khi ghé | Thư + Hải | Thái Minh |
| G3 | Chủ động đề xuất chuyện khi khách có nhu cầu | Cao + Công | Phong |
| G4 | Bật, tắt, tạm dừng hướng dẫn | Sơn + Tú | Phong |
| A1 | Hỏi đáp văn hóa tự nhiên dựa trên nguồn đã kiểm chứng | Hoàng Minh | Thái Minh |
| A2 | Dẫn tham quan tại chỗ hoặc từ xa, nhớ phiên | Hải + Thư | Thái Minh |
| A3 | Cá nhân hóa sở thích và mức quan tâm | Cao + Hoàng Minh | Vinh |
| L1 | Dựng tuyến, sắp xếp điểm dừng trong một di tích | Thư | Thái Minh |
| L2 | Giới thiệu theo khu vực | Công | Phong |
| L3 | Điều chỉnh theo thời gian còn lại và điểm đã đi | Hải | Thái Minh |

## Khi đầu vào trễ

Báo ngay ở [Vướng mắc](https://docs.google.com/spreadsheets/d/1e-GgB4T8h6Bpwy0360ErDuLeQcyd541ns126O8okyFs/edit#gid=1882331632) kèm mã, người đang chờ, hạn và cách tái hiện. Sau 30 phút báo Vinh và bên giao. Sau 2 giờ dùng mẫu có nhãn hoặc đổi thứ tự. Mỗi người giữ một việc chính. Nếu dự toán lệch hơn 2 giờ, Vinh điều phối lại phần chưa làm.

| Dấu hiệu | Người xử lý | Cách tiếp tục và điều kiện gỡ |
|---|---|---|
| D01 hoặc H01 thiếu nguồn, quyền ảnh hay lịch | Công, Cao | Ẩn ảnh thiếu quyền, hiển thị chưa xác nhận. Chỉ nhập dữ liệu thật sau khi QC xác minh. |
| FE và API khác ID hoặc kiểu dữ liệu | Bách, Hải | Chạy lại cùng mẫu, sửa hợp đồng và bộ đọc trong cùng PR. |
| Không mở được URL từ điện thoại | Bách, Sơn | Ghi thiết bị, mạng, mã bản dựng, lỗi. Kiểm lại từ điện thoại trước khi kết luận P1. |
| Chưa xác minh được đường đi | Thư, Hải | Gắn nhãn mô phỏng trên giao diện và biên bản. Vinh rà lại tại P2. |

[Biên bản kiểm tra P1 và các mốc tiếp theo](kiem-tra.md)
