# P1-03 — Kiểm tọa độ và quyền ảnh D01, D02

- Phụ trách: Trịnh Tuấn Phong (QC). Kiểm gói: Tào Quang Vinh.
- Ngày: 02/01/2027. Mã liên quan: M1, M3.
- Dữ liệu được kiểm: [PR #1](https://github.com/qvinhh2312/ai_of_culture/pull/1), nhánh `feat/P1-02-d01-d02-data`, commit `1c56616`, tệp `places.csv`, `media.csv` và các dòng nguồn tọa độ trong `sources.csv`.
- Trạng thái: **Phong đã xác nhận kết quả ở mục 4. Số liệu đối chiếu do AI hỗ trợ tra cứu.** Chờ Vinh kiểm gói.

## 1. Tọa độ

Khoảng cách tính theo đường chim bay. OpenStreetMap tra qua Nominatim ngày 02/01/2027.

| Hồ sơ | Tọa độ trong file | Đối chiếu | Kết quả sơ bộ |
|---|---|---|---|
| D01 Đại Nội Huế | 16.4697, 107.5778 | Cách điểm Hoàng thành trên OpenStreetMap (16.46897, 107.57813) khoảng 88 m. Cách tọa độ trên Wikipedia tiếng Việt khoảng 83 m. Đây là điểm đại diện cho cả khu, không phải cổng Ngọ Môn (cách khoảng 262 m). | Đạt |
| D02 Chùa Thiên Mụ | 16.4536, 107.5448 | Cách điểm chùa trên OpenStreetMap (16.45372, 107.54458) khoảng 27 m, nằm trong khung bao của chùa trên OpenStreetMap. | Đạt |

## 2. Ảnh và quyền sử dụng

Đối chiếu với thông tin tác giả và giấy phép trên trang tệp của Wikimedia Commons.

| Mã | Nội dung ảnh | Tác giả | Giấy phép | Link trong file | Kết quả sơ bộ |
|---|---|---|---|---|---|
| MED-D01-01 ([trang gốc](https://commons.wikimedia.org/wiki/File:Meridian_Gate,_Hue_(I).jpg)) | Ngọ Môn, đúng chú thích | Supanut Arunoprayote, khớp | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), khớp | HTTP 200, `image/jpeg` | Đạt |
| MED-D02-01 ([trang gốc](https://commons.wikimedia.org/wiki/File:Hue_Vietnam_Thien-Mu-Temple-and-Pagoda-01.jpg)) | Cổng và tháp chùa Thiên Mụ, đúng địa điểm | CEphoto, Uwe Aranas, khớp | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), khớp | HTTP 200, `image/jpeg` | Đạt |

Khi hiển thị ảnh phải ghi tác giả, giấy phép kèm link, và nêu nếu ảnh đã chỉnh sửa. Với D02, bản chỉnh sửa khi chia sẻ phải theo điều kiện chia sẻ tương tự của BY-SA.

## 3. Góp ý cho Công

| # | Vấn đề | Đề nghị |
|---|---|---|
| 1 | `SRC-D02-03` ghi tọa độ 16.4536, 107.5448 là từ Wikipedia tiếng Việt, nhưng trang đó ghi 16.453, 107.580, lệch gần 4 km. Giá trị trong file khớp Wikipedia tiếng Anh. | Giữ tọa độ. Đổi nguồn sang [Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Thi%C3%AAn_M%E1%BB%A5_Temple), ghi thêm đã đối chiếu OpenStreetMap. |
| 2 | `SRC-D01-03` ghi 16.4697, 107.5778, nhưng trang tiếng Việt ghi 16.470231, 107.577251 (lệch khoảng 83 m). Giá trị trong file khớp Wikipedia tiếng Anh. | Giữ tọa độ. Đổi nguồn sang [Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Imperial_City_of_Hu%E1%BA%BF), ghi thêm đã đối chiếu OpenStreetMap. |
| 3 | GPS gắn với ảnh D02 trên Commons là 16.470154, 107.577481, rơi vào khu Đại Nội. Nội dung ảnh vẫn đúng chùa Thiên Mụ. | Không lấy tọa độ hồ sơ từ ảnh này. |
| 4 | `media.csv` chỉ có link trực tiếp tới tệp ảnh. | Bổ sung link trang gốc trên Commons để ghi công và kiểm lại. |
| 5 | Ảnh D02 chụp từ trong khuôn viên, tháp Phước Duyên nằm phía sau cổng nên người xem khó nhận ra ngay. | Không bắt buộc: cân nhắc ảnh thấy rõ tháp hơn, có giấy phép phù hợp. |

Ngoài phạm vi biên bản này: nội dung mô tả, giá vé, giờ mở cửa và các nguồn còn lại (Thái Minh kiểm); `stops.csv` (chưa kiểm).

## 4. Xác nhận của Phong

| Mục | Đạt / Không đạt | Giờ xác nhận (02/01) | Ghi chú |
|---|---|---|---|
| D01 tọa độ | Đạt | 15:17 | Giữ số, đổi nguồn dẫn |
| D02 tọa độ | Đạt | 15:17 | Giữ số, đổi nguồn dẫn |
| D01 ảnh và giấy phép | Đạt | 15:17 | — |
| D02 ảnh và giấy phép | Đạt | 15:17 | Góp ý không bắt buộc: đổi ảnh thấy rõ tháp hơn |
