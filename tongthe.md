# Văn Du Huế | Kế hoạch thực hiện hai sprint đầu

**30/12/2026 – 12/01/2027 · 11 thành viên · Giờ Việt Nam (UTC+7)**

**Kết quả cần trình diễn lúc 16:00 ngày 12/01** — Khách mở bản đồ Huế, lọc một di tích, kiểm tra nguồn hoặc xem lịch lễ hội. Khách có thể ở nhà hoặc cấp GPS tại điểm, hỏi hướng dẫn viên AI bằng chữ, chọn lộ trình trong Đại Nội và rút ngắn chuyến đi mà không mất các điểm đã xem.

Đây là kế hoạch giao việc, chưa phải báo cáo thực hiện. Đích hai tuần là bản thử tích hợp trên môi trường kiểm thử. Không coi đây là ngày phát hành toàn bộ sản phẩm. Hạn cuối dự án vẫn là 02/02/2027.

## Bắt đầu tại đây

1. Mở [Google Sheets quản lý sprint](https://docs.google.com/spreadsheets/d/1e-GgB4T8h6Bpwy0360ErDuLeQcyd541ns126O8okyFs/edit). Chọn **Thành viên** rồi mở tab TV của mình. Mỗi người giữ cùng hậu tố ID qua 5 pha. Ví dụ Hải tìm `-11 |` trong file để thấy 5 việc.
2. Đọc tiêu chí ở mục 1, tìm đúng ID trong mục 4, xác định đầu vào cần nhận và người sẽ kiểm. Mã trong ngoặc vuông chỉ chức năng liên quan, gồm cả việc hỗ trợ. PM, BA, API là công việc điều phối, đặc tả và tích hợp.
3. Cập nhật tiến độ trên Sheets. Markdown giữ kế hoạch gốc, không lưu phần trăm hằng ngày. Khi phát sinh thay đổi phạm vi, sửa tài liệu này cùng PR liên quan và báo PM.
4. Ngày đầu cần chạy được bằng dữ liệu mẫu. Nếu thiếu URL repo, biến môi trường hoặc tài khoản môi trường thử, liên hệ Bách. Không đưa khóa API, tệp .env thật, tọa độ khách hoặc lịch sử trò chuyện riêng vào Git.

### Quy ước làm việc trong repo

- Đề xuất đặt tài liệu tại `docs/VanDu_Hue_KeHoach_2Tuan.md`. Nhánh theo mẫu `feat/P2-07-search`, PR bắt đầu bằng mã việc. Ưu tiên cấu trúc hiện có nếu repo đã có quy ước.
- Bách ghi trong README cách cài, cấu hình bằng .env.example, nhập mẫu, chạy, kiểm thử và khôi phục theo stack thực tế. Chưa chốt stack nên tài liệu này không giả định lệnh chạy.
- Nơi đặt đề xuất: `docs/contracts/` cho đầu vào/đầu ra và mã lỗi, `data/hue/` cho CSV được phép chia sẻ, `tests/fixtures/` cho mẫu có nhãn, `docs/qa/` cho biên bản đã loại dữ liệu riêng. Đáp án QC độc lập lưu riêng tới khi kết thúc kiểm thử.
- Mẫu PR hoặc biên bản: **ID việc · mã tính năng · thay đổi · cách chạy lại · kết quả mong đợi và thực tế · link bằng chứng · hạn chế · người kiểm**. Với dữ liệu, thay link PR bằng tệp nguồn và danh sách ID đã duyệt.
- Chỉ đánh dấu gói việc hoàn thành khi hai đầu ra có minh chứng, người kiểm xác nhận, lỗi còn mở đã có người nhận. Ngoài kiểm chức năng, kiểm cả lỗi mạng, thiếu nguồn, quyền bị từ chối và thao tác lặp nếu liên quan.

## 1. Quyết định phạm vi và thứ tự ưu tiên

Hai sprint tập trung 14 mã dưới đây. Chỉ lập lịch bên trong Đại Nội Huế (D01). Không ghép tuyến liên điểm trong thành phố. Khi có khác biệt về phân công, dùng ma trận dưới đây để xác định người chịu trách nhiệm.

| Mã | Yêu cầu được chọn | Điều kiện kiểm tra được | Chủ trì / người nghiệm thu |
|---|---|---|---|
| M1 | Bản đồ di tích, đền, chùa và lễ hội | Mở ở Huế, marker và danh sách cùng ID. Chọn cụm để mở rộng, chạm điểm mở chi tiết. Hai hồ sơ trùng tọa độ vẫn chọn riêng được. | Sơn / Phong |
| M2 | Tìm theo khu vực, khoảng cách, loại hình, sở thích | Tìm không dấu, kết hợp đủ 4 bộ lọc, có xóa lọc và trạng thái trống. Khoảng cách tính từ GPS hoặc tâm chọn tay. | Hoàng Minh / Thái Minh |
| M3 | Thông tin, ảnh, đánh giá và nguồn | Hồ sơ có mô tả, ảnh hợp quyền hoặc ghi thiếu, nguồn mở được. Hiện nhận xét đã kiểm duyệt hoặc trạng thái chưa có. Không bịa điểm sao. | Công / Phong |
| M4 | Tra lịch, hoạt động và ý nghĩa lễ hội | Chọn đúng kỳ, xem hoạt động và ý nghĩa. Kỳ chưa xác nhận hiện rõ trạng thái, không suy ra lịch 2027. | Cao / Thái Minh |
| G1 | Định vị có sự đồng ý | Chỉ xin quyền sau thao tác, từ chối vẫn chọn tay, tắt thì ngừng cập nhật. | Sơn + Bách / Phong |
| G2 | Ước tính thời gian di chuyển và phần tăng thêm khi ghé | Dùng đoạn đường đi bộ đã kiểm tra trong Đại Nội. So sánh cùng đầu và cuối, tách phút đi thêm với phút xem. Không tự quét dọc đường. | Thư + Hải / Thái Minh |
| G3 | Chủ động đề xuất chuyện khi khách có nhu cầu | Khi khách bật hướng dẫn và chọn đọc chuyện, mời xem nội dung đúng điểm. Không lặp lời mời đã bỏ qua trong phiên. | Cao + Công / Phong |
| G4 | Bật, tắt, tạm dừng hướng dẫn | Tạm dừng giữ bước, tiếp tục đúng bước. Tắt chặn cả gợi ý đang tải. | Sơn + Tú / Phong |
| A1 | Hỏi đáp văn hóa tự nhiên dựa trên nguồn đã kiểm chứng | Trả lời đúng hồ sơ, có nguồn tương ứng. Thiếu căn cứ thì nói chưa rõ, không dùng review làm sử liệu. | Hoàng Minh / Thái Minh |
| A2 | Dẫn tham quan tại chỗ hoặc từ xa, nhớ phiên | Khách chọn điểm thủ công từ xa. Hỏi xen giữa, quay lại đúng bước. Hai phiên không dùng chung lịch sử. | Hải + Thư / Thái Minh |
| A3 | Cá nhân hóa sở thích và mức quan tâm | Chọn kiến trúc hoặc lịch sử, tóm tắt hoặc chi tiết. Đổi lựa chọn thay đổi nội dung tiếp theo. | Cao + Hoàng Minh / Vinh |
| L1 | Dựng tuyến, sắp xếp điểm dừng trong một di tích | Chọn 30 hoặc 60 phút, có thứ tự, thời gian từng chặng, đường ra và phương án khi thiếu giờ. | Thư / Thái Minh |
| L2 | Giới thiệu theo khu vực | Chọn từng điểm dừng hiện đúng nội dung, nguồn, bước kế tiếp. Không yêu cầu GPS trong nhà. | Công / Phong |
| L3 | Điều chỉnh theo thời gian còn lại và điểm đã đi | Khóa phần đã đi, tính lại phần còn lại, xem chênh lệch trước khi áp dụng. Hủy giữ nguyên tuyến. | Hải / Thái Minh |

**Không giao trong hai tuần** — QR, chatbot điều khiển bản đồ, tự quét bán kính hoặc tuyến phía trước, module chuyện 30–60 giây riêng, chỉnh mức chủ động nhiều cấp, camera, nhận diện ảnh, Photo-to-Story, đồ thị tri thức, thẻ, giọng nói, video, 3D, thu phí. Ảnh hồ sơ là ảnh biên tập sẵn. Vẫn có hỏi đáp bằng chữ và lời mời xem chuyện theo yêu cầu. Đánh giá ở chế độ đọc. Bản đồ là màn hình web ưu tiên điện thoại, danh sách bên cạnh trên máy tính và kéo lên từ dưới trên điện thoại.

### Trách nhiệm theo thành viên

Chủ trì chịu trách nhiệm phối hợp và tập hợp bằng chứng cho mã tính năng. Người kiểm đầu ra tại mục 4 xác nhận gói việc. Người nghiệm thu tại mục 1 kết luận tính năng, kể cả khi người khác chạy thử.

| Thành viên | Chủ trì hoặc đồng chủ trì | Nghiệm thu |
|---|---|---|
| Vinh | — | A3 |
| Công | M3, G3, L2 | — |
| Phong | — | M1, M3, G1, G3, G4, L2 |
| Tú | G4 | — |
| Thái Minh | — | M2, M4, G2, A1, A2, L1, L3 |
| Sơn | M1, G1, G4 | — |
| Hoàng Minh | M2, A1, A3 | — |
| Cao | M4, G3, A3 | — |
| Thư | G2, A2, L1 | — |
| Bách | G1 | — |
| Hải | G2, A2, L3 | — |

G1 do Sơn làm giao diện xin quyền và chọn tâm, Bách kiểm dữ liệu và nhật ký, Phong nghiệm thu. Phong kết luận 6 mã, Thái Minh 7 mã, Vinh 1 mã. Việc kiểm gói của đồng nghiệp không thay thế kết luận tính năng.

## 2. Lịch điều hành

Ngày 30–31/12 là thời gian chuẩn bị, chỉ đối chiếu tài liệu sẵn có. Không ghi nhận hoàn thành mặc định hoặc giao việc hồi tố. **Việc đầu tiên lúc 08:30 ngày 02/01** là Vinh và Tú khóa phạm vi, Công và Cao đưa mẫu, Bách chốt hợp đồng dữ liệu. FE, BE và QC dùng mẫu ngay, không chờ đủ 15 hồ sơ.

| Pha | Sprint | Ngày làm trong tháng 01/2027 | Hạn và sản phẩm bắt buộc | Phụ thuộc |
|---|---|---|---|---|
| P1 | S1 · 30/12–05/01 | 02–03 | 02/01 17:30 chốt thay đổi SRS. 03/01 17:30 chạy khung với 2 di tích + 1 lễ hội. | 14 mã mục 1 |
| P2 | S1 | 04–05 | 05/01 17:30 demo bản đồ, bộ lọc, hồ sơ, lịch, GPS, 5 + 2 và sơ đồ nội khu. | P1, dữ liệu đợt 1 |
| P3 | S2 · 06–12/01 | 06–07 | 07/01 17:30 chạy hỏi đáp có nguồn, dẫn từ xa, tính tuyến đầu tiên, 8 + 4. | P2, đồ thị đường đi và nguồn |
| P4 | S2 | 08–09 | 09/01 17:30 khóa chức năng, tích hợp 10 + 5, chỉnh lịch, cá nhân hóa và kiểm soát hướng dẫn. | P3, 15 hồ sơ đã kiểm |
| P5 | S2 | 11–12 | 11/01 17:30 chốt bản ứng viên. 12/01 15:00 quyết định demo, 16:00 trình diễn, 17:30 khóa báo cáo. | P4, kiểm thử độc lập |

**Cân tải dự kiến** — 10 ngày công, mỗi người 5 pha × 12 giờ công = **60 giờ**, toàn đội 660 giờ. Mỗi ngày 08:30–11:30 và 13:00–16:00 làm việc đã ước lượng. 16:00–17:30 dành cho phối hợp, kiểm tra chéo và dự phòng. 12 giờ/ngày là giới hạn khả dụng, không lấy làm sản lượng. Lịch đề xuất nghỉ 01 và 10/01, làm cuối tuần 02, 03, 09/01. Vinh xác nhận lịch khi mở sprint. Đây là cân bằng theo công dự tính, chưa có dữ liệu năng suất thực tế.

**Nhịp hằng ngày** — 08:30 báo việc và vướng mắc, 11:30 cập nhật phụ thuộc, 16:00 nộp bằng chứng, 17:30 người kiểm trả kết quả. Riêng ngày 12/01 nộp lúc 14:00, kiểm xong 15:00. Không giao thêm việc trong giờ dự phòng. Nếu lệch dự toán trên 2 giờ, Vinh chuyển một phần việc chưa bắt đầu cho người còn dung lượng, cập nhật cả hai dòng. Mỗi người chỉ có một việc chính đang làm.

## 3. Danh mục dữ liệu Huế

Mỗi mã là một hồ sơ. Các điểm dừng bên trong Đại Nội không cộng vào chỉ tiêu 10 di tích. Mốc dưới đây là hạn **nhập và kiểm xong**, không chỉ là tìm được tên. Nguồn ở cuối mục là đầu mối nghiên cứu, chưa thay thế xác minh từng hồ sơ.

| Đợt | Hạn nhập → hạn kiểm | Công phụ trách di tích | Cao phụ trách lễ hội | Lũy kế |
|---|---|---|---|---|
| 1 | 03/01 11:30 → 15:00 | D01 Đại Nội Huế, D02 chùa Thiên Mụ | H01 Lễ hội đền Huyền Trân | 2 + 1 |
| 2 | 05/01 11:30 → 15:00 | D03 lăng Minh Mạng, D04 lăng Khải Định, D05 lăng Tự Đức | H02 Lễ hội điện Huệ Nam | 5 + 2 |
| 3 | 07/01 11:30 → 15:00 | D06 điện Hòn Chén, D07 cung An Định, D08 đàn Nam Giao | H03 Hội vật làng Sình, H04 Lễ hội Cầu ngư làng Thai Dương | 8 + 4 |
| 4 | 09/01 11:30 → 15:00 | D09 lăng Gia Long, D10 lăng Đồng Khánh | H05 Hội vật làng Thủ Lễ | 10 + 5 |

- **Công** xác minh lịch sử và nội dung D. **Cao** xác minh kỳ lễ hội, hoạt động, ý nghĩa và chuẩn hóa tài liệu hỏi đáp. **Phong** hỗ trợ tọa độ, ảnh, quyền sử dụng. **Thái Minh** hỗ trợ tra nguồn, ngày âm/dương và kiểm trùng. Từ P3 hai QC chuyển trọng tâm sang kiểm thử.
- **Kiểm độc lập** — Thái Minh kiểm hồ sơ D, Phong kiểm H. Người hỗ trợ tạo dữ liệu không tự duyệt trường mình làm. Bách chỉ nhập dòng đạt, phản hồi ID lỗi trước 15:30. Công/Cao sửa trước 16:00, kiểm lại trước 17:00. Vinh xử lý hồ sơ chưa đạt, không tính bù bằng dữ liệu giả.
- **Trường chung** — ID, tên và tên khác, loại, khu vực hiện hành, địa chỉ, vĩ độ/kinh độ, chủ đề, tóm tắt, chi tiết, ảnh, chú thích, quyền ảnh, URL nguồn, đơn vị phát hành, ngày kiểm tra, người soạn, người kiểm, trạng thái. Ưu tiên cơ quan quản lý. Nếu hai nguồn bất đồng, ẩn phần mâu thuẫn. Tối thiểu một nguồn có thẩm quyền cho mỗi hồ sơ, trích dẫn gắn với từng nội dung AI dùng.
- **D** thêm giờ, phí, thời lượng, đánh giá có nguồn hoặc trạng thái trống. **H** thêm năm, loại lịch, khung giờ, địa điểm, hoạt động, ý nghĩa, trạng thái xác nhận. Nếu chưa có lịch 2027 thì ghi rõ kỳ có tư liệu và “Chưa công bố lịch 2027”. Không sao chép năm trước. H02 và D06 dùng ID riêng dù có thể cùng vị trí.
- **D01** — Năm điểm dự kiến để khảo sát gồm Ngọ Môn, điện Thái Hòa, Hiển Lâm Các, Thế Miếu và Cửu Đỉnh. Thêm nút ra riêng. Công soạn mô tả, Cao đối chiếu sơ đồ và nguồn, Thư lưu từng cạnh có hướng, phút đi và phút xem. Xác minh lối đi trước khi gắn nhãn tuyến thực. Thiếu căn cứ thì ghi “tuyến mô phỏng”, không chỉ đường như dữ liệu thực địa.
- **Đầu ra** — places.csv, festivals.csv, sources.csv, media.csv, stops.csv, edges.csv và qa.csv. Dùng UTF-8, ID bất biến, trạng thái nháp / chờ kiểm / đạt / trả lại. Mỗi đợt có biên bản số dòng đạt, thiếu và lý do.

Nguồn khởi đầu cho nhóm Data

- [Trung tâm Bảo tồn Di tích Cố đô Huế](https://vdt.hueworldheritage.org.vn/) · [Đại Nội](https://vdt.hueworldheritage.org.vn/diem-den/dai-noi) · [Cung An Định](https://eticket.hueworldheritage.org.vn/diem-den/cung-an-dinh) · [Đàn Nam Giao](https://eticket.hueworldheritage.org.vn/diem-den/dan-nam-giao).
- [Đền Huyền Trân, kỳ 2026](https://hue.gov.vn/Du-khach/Thong-tin-du-khach/Su-kien/Chi-tiet-su-kien/mlid/20eb1896-be08-f111-9a80-1866dae8d0c9) · [Điện Huệ Nam](https://hue.gov.vn/Du-khach/Thong-tin-du-khach/Su-kien/Chi-tiet-su-kien/mlid/933ea8cf-e80a-f011-9a7c-1866dae8d0c9) · [Hội vật làng Sình](https://svhttdl.hue.gov.vn/tin-chuyen-trang-phong-trao/soi-noi-hoi-vat-lang-sinh.html).
- [Cổng thông tin TP Huế](https://hue.gov.vn/) — Cao tra cứu riêng H04, H05 theo tên làng và năm. Không sử dụng danh mục này làm bằng chứng về lịch sắp diễn ra.

## 4. Bảng công việc theo người và ngày

Mỗi gói 12 giờ dự toán, gồm hai ngày 6 giờ. Thời gian kiểm, làm tài liệu và xử lý lỗi nằm trong dự toán. Ngày 12/01 tính cả phần hỗ trợ kiểm lại, demo và tổng kết sau khi nộp bằng chứng. Mốc sớm ghi trong ô được ưu tiên. Nếu có hai người chủ trì, mỗi người chịu trách nhiệm phần việc của mình.

### Điểm bàn giao bắt buộc giữa các nhóm

| Hạn | Người giao → người nhận | Đầu vào cần có |
|---|---|---|
| 02/01 10:30 | Công, Cao → Bách, Sơn, Tú, Hoàng Minh | D01, H01, mã nguồn tài liệu, dữ liệu thiếu và trạng thái lịch |
| 02/01 11:30 | Bách, Hoàng Minh, Thư, Hải → FE và QC | Ví dụ yêu cầu, kết quả và lỗi cho tìm kiếm, hỏi đáp, phiên, tuyến |
| 04/01 11:30 | Hoàng Minh → Sơn | Bộ lọc dùng được trên mẫu. GPS tính khoảng cách tại thiết bị |
| 05/01 11:30 | Công, Cao → Thư → Hải | Năm điểm dừng, căn cứ đường đi. Thư giao cạnh trước 15:00, Hải dùng mẫu trước đó |
| 06/01 16:00 | Thư, Hoàng Minh → Hải, Tú | Tuyến và ID bước, câu trả lời gắn nguồn. Nếu chờ API, dùng mẫu cùng cấu trúc |
| 08/01 16:00 | Thư, Tú, Sơn, Cao, Công → Hải, Hoàng Minh | Hàm tính lại, màn so sánh, trạng thái hướng dẫn, lời mời theo điểm |
| 09/01 15:30 | Bách → hai QC | Kết quả nhập đợt cuối. Kiểm trước trên 12 hồ sơ, chạy lại phần thay đổi sau nhập |
| 11/01 17:30 | Bách → cả nhóm | Mã bản ứng viên, URL và cách khôi phục. Ngày 12/01 chỉ kiểm trên bản khóa cuối |

### Cân tải và kiểm chéo

Mỗi người 5 gói, 60 giờ. QC dùng các bộ kiểm tự động hoặc bằng chứng tự kiểm của người làm để giảm thao tác lặp. Thái Minh tập trung kết luận kỹ thuật, Phong thực hiện thêm hồi quy giao diện. Vinh theo dõi tải thực lúc 11:30. Khi vượt dự toán, chuyển khâu chuẩn bị mẫu, tái hiện lỗi hoặc ghi minh chứng, không tự đổi người nghiệm thu. Các đầu việc từ 16:00 tới 17:30 chỉ dành cho phối hợp, kiểm tra và chốt kết quả.


### P1 · Khóa phạm vi và dựng khung · 02/01 – 03/01

**Điều kiện kết pha** — Mở bản thử từ điện thoại, xem được 3 hồ sơ đầu. Mỗi nhóm chứng minh đọc cùng mã D01.

| ID | Người làm | 02/01 · 16:00 | 03/01 · 16:00 | Kiểm đầu ra |
|---|---|---|---|---|
| P1-01 | Tào Quang Vinh (PM) | [PM] 09:00 chốt 14 mã, 11 chủ thể trách nhiệm và lịch làm. Ghi quyết định vào repo. | Chạy D01 từ điện thoại, kiểm 3 hồ sơ và ghi phụ thuộc còn mở cho P2. | Tú |
| P1-02 | Nguyễn Thành Công (AI/Data) | [M3 L2] 10:30 gửi mẫu D01 có nguồn, ảnh, quyền, nhận xét rỗng và mã điểm dừng. | 11:30 nộp D01–02. Sửa dòng bị trả và bàn giao mẫu hồ sơ cho Tú. | Thái Minh |
| P1-03 | Trịnh Tuấn Phong (QC) | [M1 M3 G1] Kiểm tọa độ và quyền ảnh D01–02. Viết 4 ca bản đồ, hồ sơ và GPS. | Kiểm H01 độc lập. So 3 ID giữa bản đồ và danh sách, chụp lỗi mobile. | Vinh |
| P1-04 | Trần Minh Tú (BA/FE) | [BA G4] Vẽ luồng mobile, trạng thái bật, dừng, tiếp tục, tắt. Chốt đặc tả với Vinh 17:30. | Giao mẫu hồ sơ, lịch lễ hội, lỗi dữ liệu và sơ đồ trạng thái G4 cho Sơn. | Vinh |
| P1-05 | Lã Thái Minh (QC) | [M2 M4 A1] Tra nguồn H01, quy ước lịch âm/dương. Viết ca tìm không dấu, sai kỳ và thiếu nguồn. | Kiểm D01–02 độc lập. Bàn giao bộ dữ liệu trùng ID, sai tọa độ và đáp án. | Vinh |
| P1-06 | Đào Đức Sơn (FE) | [M1 G1] Dựng bản đồ OpenStreetMap tâm Huế, ghi công nguồn và bảng kéo mobile. | Nối 3 hồ sơ, chạm mở chi tiết, giữ zoom khi đóng. Đặt nút GPS chưa tự xin quyền. | Phong |
| P1-07 | Đặng Khắc Hoàng Minh (AI/BE) | [M2 A1] 11:30 giao quy tắc chuẩn hóa tên, 4 bộ lọc và mẫu câu trả lời có nguồn. | Viết bộ lọc thử 3 hồ sơ và dịch vụ hỏi D01 giả lập. Trả rỗng khi thiếu căn cứ. | Thái Minh |
| P1-08 | Phùng Văn Thanh Cao (AI/Data) | [M4 G3 A3] 10:30 giao H01, tách kỳ, hoạt động, ý nghĩa, chủ đề và trạng thái xác nhận. | 11:30 nộp H01. Gắn nguồn và soạn ví dụ cùng điểm theo hai chủ đề. | Phong |
| P1-09 | Đỗ Anh Thư (AI/BE) | [L1 G2 A2] 11:30 chốt cấu trúc nút, cạnh, lối ra và bước tour với Hải. | Giao tuyến giả lập 3 nút, phép tính phút và ca không có đường ra. | Thái Minh |
| P1-10 | Nguyễn Ngọc Bách (BE/DevOps) | [G1 API] 11:30 chốt API, kho mã, cấu hình mẫu và quy tắc không lưu GPS khách. | Dựng môi trường thử, nhập 3 hồ sơ sau kiểm, bàn giao URL và lệnh chạy. | Hải |
| P1-11 | Trần Thanh Hải (FE/BE) | [A2 G2 L3] Chốt trạng thái phiên, ID bước và hợp đồng bản nháp lịch với Thư. | Dựng lớp gọi API, nối tour giả lập và lịch. Thử tải, rỗng, lỗi, thử lại. | Tú |

### P2 · Hoàn chỉnh luồng bản đồ và dữ liệu nền · 04/01 – 05/01

**Điều kiện kết pha** — Chạy M1–M4 và G1 với 7 hồ sơ. Chốt sơ đồ D01, điểm ra và giả định thời gian. Áp dụng mốc khóa phạm vi 05/01.

| ID | Người làm | 04/01 · 16:00 | 05/01 · 16:00 | Kiểm đầu ra |
|---|---|---|---|---|
| P2-01 | Tào Quang Vinh (PM) | [PM] Chốt kịch bản 30/60 phút, rà nguồn sơ đồ và phân loại tuyến thật hoặc mô phỏng. | Điều hành demo 7 hồ sơ. Chốt M1–M4, G1 theo biên bản QC và xếp lỗi S2. | Tú |
| P2-02 | Nguyễn Thành Công (AI/Data) | [M3 L2] Soạn D03–05, kiểm mô tả, nguồn, ảnh, giá và tình trạng nhận xét. | 11:30 nộp D03–05 và stops.csv gồm 5 điểm D01. Kiểm hồ sơ hiển thị với Tú. | Phong |
| P2-03 | Trịnh Tuấn Phong (QC) | [M1 M3 G1] Hỗ trợ ảnh, tọa độ D03–05. Thiết kế 8 ca bản đồ, hồ sơ và GPS. | Kiểm H02. Chạy 8 ca, lưu bằng chứng M1, M3, G1 gồm từ chối và thu hồi GPS. | Vinh |
| P2-04 | Trần Minh Tú (BA/FE) | [M3 M4 G4] Dựng màn hồ sơ từ mẫu Công, có nguồn và trạng thái thiếu ảnh, giá, đánh giá. | Nối lịch theo kỳ của Cao, nhãn chưa công bố và bộ điều khiển G4 dạng mẫu. | Công |
| P2-05 | Lã Thái Minh (QC) | [M2 M4] Tra lịch H02, tạo 6 ca lọc kết hợp, khoảng cách biên, thiếu lịch và sai năm. | Kiểm D03–05. Chạy 6 ca, lưu kết quả M2 và M4 trên bộ 7 hồ sơ. | Vinh |
| P2-06 | Đào Đức Sơn (FE) | [M1 G1] Làm cụm điểm, chọn ID trùng tọa độ, xin GPS theo thao tác và chọn tâm tay. | Nối bộ lọc Hoàng Minh, dừng cập nhật GPS khi tắt. Giao bản mobile cho Phong. | Phong |
| P2-07 | Đặng Khắc Hoàng Minh (AI/BE) | [M2 A1] 11:30 giao hàm tìm không dấu, kết hợp khu vực, loại, chủ đề và bán kính cho Sơn. | Đối chiếu 7 ID và biên 5 km. Truy xuất đúng đoạn nguồn theo ID đã duyệt. | Thái Minh |
| P2-08 | Phùng Văn Thanh Cao (AI/Data) | [M4 A3] Soạn H02, kiểm kỳ và hoạt động. Giao Tú mẫu có lịch, hoãn và chưa công bố. | 11:30 nộp H02. Soát lịch hiển thị và giao 10 câu mẫu gắn chủ đề, nguồn. | Thái Minh |
| P2-09 | Đỗ Anh Thư (AI/BE) | [L1 G2] Dựng edges.csv từ sơ đồ D01, nút ra, hướng đi và trạng thái xác minh. | Kiểm cùng Công và Cao. Giao Hải đồ thị có phút đi và ví dụ ghé thêm. | Thái Minh |
| P2-10 | Nguyễn Ngọc Bách (BE/DevOps) | [G1 API] Hoàn thiện API nội dung và kiểm tọa độ điểm. Không nhận hoặc ghi GPS riêng của khách. | Nhập đợt 2 không trùng ID. Kiểm log và quyền GPS với Sơn, lưu bản sao. | Phong |
| P2-11 | Trần Thanh Hải (FE/BE) | [G2 A2 L3] Dựng giao diện hiển thị phút đi, phút xem, chênh lệch dựa trên hợp đồng P1. | Nối mẫu tuyến của Thư, giữ bước khi đổi màn. Giao mẫu lịch và ca lỗi cho QC. | Thư |

### P3 · Nối AI và lịch nội khu · 06/01 – 07/01

**Điều kiện kết pha** — Dùng dữ liệu thật đã kiểm cho câu trả lời. Chạy D01 từ xa, xem đúng nguồn, có tuyến gồm giờ đi và giờ ra. Đạt 12 hồ sơ.

| ID | Người làm | 06/01 · 16:00 | 07/01 · 16:00 | Kiểm đầu ra |
|---|---|---|---|---|
| P3-01 | Tào Quang Vinh (PM) | [PM] Viết 5 kịch bản demo gồm GPS, từ xa, nguồn, lịch và thời gian thiếu. | Chạy 2 hành trình không GPS, kiểm 12 hồ sơ và chốt danh sách lỗi tích hợp. | Tú |
| P3-02 | Nguyễn Thành Công (AI/Data) | [L2 M3 G3] Soạn D06–08. Chuẩn hóa ID, mô tả, nguồn và bước kế tiếp của 5 điểm D01. | 11:30 nộp đợt 3. Giao dữ liệu L2 cho Hải, đối chiếu từng điểm với Phong. | Phong |
| P3-03 | Trịnh Tuấn Phong (QC) | [L2 G3 G4] Viết ca chuyển điểm nhanh, ảnh lỗi, gợi ý muộn và tiếp tục tour. | Kiểm H03–04. Nghiệm thu L2 trên 5 điểm, gửi bằng chứng tour từ xa cho Thái Minh. | Vinh |
| P3-04 | Trần Minh Tú (BA/FE) | [G4 A3] Dựng khung hỏi đáp, nút nguồn, chọn chủ đề, độ sâu và chế độ tham quan. | Nối giao diện với Hải và Hoàng Minh. Dựng mô phỏng phản hồi muộn cho G4. | Sơn |
| P3-05 | Lã Thái Minh (QC) | [A1 A2 G2 L1] Tính tay 30/60 phút, chuẩn bị hai phiên và khóa bộ 10 câu độc lập. | Kiểm D06–08. Chạy ca lõi A1, A2, G2, L1, đối chiếu đầu ra tự kiểm của nhóm. | Vinh |
| P3-06 | Đào Đức Sơn (FE) | [M1 G1 G4] Nối điểm chọn trên bản đồ với tour, hiển thị 5 điểm nội khu và lối ra. | Giữ zoom và điểm chọn khi chuyển màn. Nối sự kiện bật, tắt với giao diện Tú. | Phong |
| P3-07 | Đặng Khắc Hoàng Minh (AI/BE) | [A1 A3] Nối kho đã duyệt, trích nguồn và xử lý câu mơ hồ, ngoài dữ liệu. | Trả lời theo chủ đề, độ sâu của Cao. Chạy 10 câu mẫu và lưu nguồn đối chiếu. | Thái Minh |
| P3-08 | Phùng Văn Thanh Cao (AI/Data) | [M4 A3 G3] Soạn H03–04 và mẫu tóm tắt, chi tiết theo kiến trúc hoặc lịch sử. | 11:30 nộp đợt 3. Giao thêm 10 câu mẫu, đối chiếu chủ đề với Hoàng Minh. | Vinh |
| P3-09 | Đỗ Anh Thư (AI/BE) | [L1 G2 A2] Tính tuyến 30/60 phút gồm lối ra. Trả ID từng bước và phần thời gian ghé thêm. | Giao API cho Hải, kiểm thiếu cạnh, thiếu 1 phút và đồng bộ bước tour khi hỏi xen. | Thái Minh |
| P3-10 | Nguyễn Ngọc Bách (BE/DevOps) | [API A1 A2] Tạo chỉ mục nội dung đạt, tách dữ liệu phiên và ẩn dữ liệu riêng khỏi log. | Nhập đợt 3, triển khai dịch vụ hỏi và lịch. Kiểm kết nối và thu hồi nguồn. | Hoàng Minh |
| P3-11 | Trần Thanh Hải (FE/BE) | [A2 G2 L3] Nối phiên với bước tour tại chỗ và từ xa. Tách hai phiên thử, giữ bước khi hỏi. | Nối tuyến của Thư và nội dung Công, hiện phút tăng khi ghé, tổng và lối ra. | Thái Minh |

### P4 · Tích hợp đủ tính năng và khóa dữ liệu · 08/01 – 09/01

**Điều kiện kết pha** — Đủ 15 hồ sơ đạt kiểm tra. Chạy cả 14 mã có bằng chứng. Khóa tính năng lúc 17:30, chuyển lỗi còn lại sang P5.

| ID | Người làm | 08/01 · 16:00 | 09/01 · 16:00 | Kiểm đầu ra |
|---|---|---|---|---|
| P4-01 | Tào Quang Vinh (PM) | [PM A3] Rà 14 mã và kiểm A3 với hai chủ đề, hai mức chi tiết trên cùng một điểm. | Kết luận A3, tổng hợp 14 mã và lỗi. Khóa tính năng lúc 17:30. | Tú |
| P4-02 | Nguyễn Thành Công (AI/Data) | [M3 L2 G3] Soạn D09–10 và lời mời theo từng điểm D01. Loại nội dung không có nguồn. | 11:30 nộp đợt 4. Cùng Cao kiểm lời mời đúng điểm và xuất 10 hồ sơ D. | Phong |
| P4-03 | Trịnh Tuấn Phong (QC) | [G3 G4] Chạy bỏ qua lời mời, tạm dừng, tắt khi tải và tiếp tục đúng bước. | Kiểm H05. Kết luận G3–G4, hồi quy M1, M3, G1, L2 trên hai kích thước. | Vinh |
| P4-04 | Trần Minh Tú (BA/FE) | [G4 L3] Hoàn thiện trạng thái nút và chặn phản hồi muộn cùng Sơn. Dựng bảng so sánh lịch. | Nối xác nhận và hủy với Hải. Kiểm nút trên mobile và chuyển trạng thái G4. | Phong |
| P4-05 | Lã Thái Minh (QC) | [L3 A2 G2] Thử giữ chặng đã đi, hủy sửa, gửi trùng, sai lối ra và cách ly phiên. | Kiểm D09–10. Kết luận L3, hồi quy 6 mã còn lại thuộc trách nhiệm Thái Minh. | Vinh |
| P4-06 | Đào Đức Sơn (FE) | [G4 M1 G1] Gắn sự kiện dừng, tiếp tục và hủy lời mời khi tắt. Tách quyền GPS khỏi G4. | Thử phản hồi đến muộn cùng Tú. Sửa trùng D06/H02, mất nền và giữ điểm chọn. | Phong |
| P4-07 | Đặng Khắc Hoàng Minh (AI/BE) | [A3 A1 G3] Nối cấu hình của Cao, đổi chủ đề hoặc độ sâu từ lượt tiếp theo. Không tự đổi lịch. | Chạy đủ 20 câu mẫu, ghi khác biệt A3 cho Vinh. Kiểm AI chỉ dùng nguồn đạt. | Vinh |
| P4-08 | Phùng Văn Thanh Cao (AI/Data) | [G3 A3 M4] Soạn H05. Chốt điều kiện mời đọc, danh sách đã bỏ qua và nội dung theo chủ đề. | 11:30 nộp H05. Ghép lời mời với Công, kiểm không lặp và giao bộ 20 câu mẫu. | Phong |
| P4-09 | Đỗ Anh Thư (AI/BE) | [L1 G2 A2] Cung cấp hàm tính lại phần còn lại cho Hải, giữ bước và kiểm đường ra. | Kiểm 3 tuyến độc lập, xác minh phút tăng, không tính lại thời gian đã đi. | Thái Minh |
| P4-10 | Nguyễn Ngọc Bách (BE/DevOps) | [G1 API] Kiểm log vị trí, thử sao lưu và khôi phục. Kiểm xóa phiên khách. | Nhập đợt 4, đồng bộ 15 hồ sơ, khóa bản tích hợp có mã dựng và URL. | Hải |
| P4-11 | Trần Thanh Hải (FE/BE) | [L3 A2 G2] Tạo nháp từ vị trí hiện tại, khóa điểm đã đi và tính chênh lệch với lịch gốc. | Nối UI Tú. Xác nhận, hủy, chống gửi trùng và khôi phục khi mất mạng. | Thái Minh |

### P5 · Kiểm thử độc lập, sửa lỗi và bàn giao · 11/01 – 12/01

**Điều kiện kết pha** — Gửi bằng chứng trước 14:00. Vinh và hai QC đánh giá 15:00. Demo 16:00 và ghi kết quả thật lúc 17:30.

| ID | Người làm | 11/01 · 16:00 | 12/01 · 14:00 | Kiểm đầu ra |
|---|---|---|---|---|
| P5-01 | Tào Quang Vinh (PM) | [PM A3] 11:30 phân loại lỗi, chốt người sửa. Kiểm lại A3 và chuẩn bị biên bản 14 mã. | 14:00 tập hợp bằng chứng. 15:00 quyết định, 16:00 demo, 17:30 chốt báo cáo. | Tú |
| P5-02 | Nguyễn Thành Công (AI/Data) | [M3 G3 L2] Sửa hồ sơ, nguồn và lời mời sai điểm. So 5 điểm với bước kế tiếp. | Bàn giao 10 D, 5 điểm, nguồn và ảnh. Chạy lại M3, G3, L2 cho Phong. | Phong |
| P5-03 | Trịnh Tuấn Phong (QC) | [M1 M3 G1 G3 G4 L2] Hồi quy 6 mã trên mobile và desktop, lưu lỗi có bước tái hiện. | 09:00 kiểm bản đồ, 10:00 kiểm hướng dẫn. 13:00 kiểm lại, giao 6 kết luận trước 14:00. | Vinh |
| P5-04 | Trần Minh Tú (BA/FE) | [G4 BA] Rà 14 mã và người nghiệm thu, sửa hiển thị G4, hồ sơ và lịch so sánh. | Bàn giao ma trận truy vết, link bằng chứng và hướng dẫn sử dụng trước 14:00. | Vinh |
| P5-05 | Lã Thái Minh (QC) | [M2 M4 G2 A1 A2 L1 L3] Hồi quy 7 mã, tính tay các tuyến, chốt đáp án độc lập và tách bộ thử. | 09:30 kiểm dữ liệu, 10:30 chấm AI, 11:00 kiểm tuyến, 13:00 kiểm lại 7 mã. | Vinh |
| P5-06 | Đào Đức Sơn (FE) | [M1 G1 G4] Sửa lỗi bản đồ, quyền GPS và hủy gợi ý. Chạy lại các ca Phong trả. | Bàn giao ảnh thử trên điện thoại, ca từ chối GPS và tắt khi đang tải. | Phong |
| P5-07 | Đặng Khắc Hoàng Minh (AI/BE) | [M2 A1 A3] Sửa lọc kết hợp, truy xuất và cá nhân hóa. Không đọc bộ đáp án độc lập. | Chạy lại 20 câu mẫu, giao log nguồn và kết quả M2, A1, A3 cho QC và Vinh. | Thái Minh |
| P5-08 | Phùng Văn Thanh Cao (AI/Data) | [M4 G3 A3] Kiểm 5 kỳ lễ hội, bổ sung nguồn, sửa lời mời lặp và nội dung khác chủ đề. | Giao 5 H, lịch đã xác minh, danh mục 20 câu và minh chứng G3, A3. | Thái Minh |
| P5-09 | Đỗ Anh Thư (AI/BE) | [G2 A2 L1] Sửa sai số thời gian, thứ tự và lối ra. Thử bước tour và trường hợp hết giờ. | 11:00 đối chiếu cùng QC. Bàn giao 3 bộ tuyến, phép tính và nhãn mô phỏng. | Thái Minh |
| P5-10 | Nguyễn Ngọc Bách (BE/DevOps) | [G1 API] Thử phục hồi và rà log GPS. 16:00 nộp bằng chứng, 17:30 chốt bản ứng viên. | 11:30 khóa bản demo. Giao URL, mã dựng, hướng dẫn chạy và phương án phục hồi. | Hải |
| P5-11 | Trần Thanh Hải (FE/BE) | [G2 A2 L3] Sửa mất bước, hiển thị thời gian và ghi lịch trùng. Kiểm tách hai phiên. | Giao sơ đồ trạng thái, video sửa và hủy lịch. Kiểm lại tích hợp lúc 13:00. | Thái Minh |

## 5. Theo dõi sprint và xử lý chậm tiến độ

| Hạng mục | S1 · 30/12–05/01 | S2 · 06–12/01 | Người báo cáo | Thước đo |
|---|---|---|---|---|
| Phạm vi, BRD, SRS | P1–P2 | P5 truy vết | Vinh, Tú | 14 mã có ca kiểm |
| Thu thập và kiểm dữ liệu | 5 D + 2 H | 10 D + 5 H lũy kế | Công, Cao | Hồ sơ đạt / 15 |
| Giao diện và API | M1–M4, G1 | G2–G4, A1–A3, L1–L3 | Sơn, Hải, Tú, Bách | Mã đạt / 14 |
| AI và tuyến nội khu | Mẫu và dữ liệu | Truy xuất, phiên, tuyến, tích hợp | Hoàng Minh, Thư, Hải, Cao, Công | Ca đúng / ca đã chạy |
| Triển khai | Khung và nhập 2 đợt | Nhập 2 đợt, sao lưu, phục hồi | Bách | Link và mã bản dựng |
| QC | Hỗ trợ dữ liệu, ca kiểm nền | Kiểm tích hợp rồi hồi quy độc lập | Phong, Thái Minh | Lỗi mở theo mức và mã |

**Phân bổ mỗi QC** — P1 và P2 mỗi pha 6 giờ hỗ trợ Data, 6 giờ kiểm thử. P3 và P4 mỗi pha 2 giờ kiểm dữ liệu, 10 giờ kiểm tích hợp. P5 dành cả 12 giờ cho hồi quy và bằng chứng. Tổng 16 giờ hỗ trợ dữ liệu và 44 giờ kiểm thử mỗi người. Phong nghiệm thu M1, M3, G1, G3, G4, L2. Thái Minh nghiệm thu M2, M4, G2, A1, A2, L1, L3. Vinh nghiệm thu A3. Người kiểm đầu ra trong bảng việc xác nhận đủ tài liệu. Kết luận tính năng căn cứ người nghiệm thu ở mục 1.

### Cập nhật trên tab TV

- G chọn mốc, H chọn ngoại lệ, K ghi phụ thuộc. L/M đề xuất hạn mới, N ghi lý do, O/P đính bằng chứng. Q/R nhập giờ đã dùng và còn lại. S dành cho giờ xác nhận, U ghi thời điểm cập nhật. Xem hạn áp dụng ở V/W và hạn kiểm ở Y.
- Không sửa công thức tại bảng chung. Không chọn Đạt khi chưa được người kiểm xác nhận. Việc bị chặn phải có dòng tại Vướng mắc.

### Quy tắc cập nhật

1. Đổi “Chưa báo” thành Chưa làm / Đang làm / Bị chặn / Chờ kiểm / Cần sửa / Đạt. Không tự mặc định tiến độ nếu chưa báo cáo.
2. Chấm 0% khi chưa bắt đầu, 25% khi có sản phẩm nháp, 50% khi có bằng chứng mốc đầu, 80% khi nộp đủ hai mốc, 100% khi người kiểm xác nhận. Việc bị chặn giữ % đã chứng minh.
3. S1 có 22 gói = 264 giờ. S2 có 33 gói = 396 giờ. Tiến độ sprint bằng tổng % các gói chia số gói. Gói chưa báo tạm tính 0 trong báo cáo và ghi số gói thiếu cập nhật. Tách tiến độ công việc khỏi tỷ lệ tính năng đạt.
4. Báo chặn ngay khi phát hiện. Sau 30 phút chưa giải quyết, tag Vinh cùng người cung cấp đầu vào. Quá 2 giờ thì dùng mẫu có nhãn để tiếp tục phát triển hoặc đổi thứ tự việc. Không tính mẫu là dữ liệu nghiệm thu.
5. Hồ sơ lỗi phải ghi mã, bước tái hiện, kỳ vọng, kết quả, thiết bị, ảnh/log và hạn sửa. Lỗi chặn luồng hoặc sai nguồn nghiêm trọng phải báo ngay, có người xử lý sau 30 phút. Lỗi khác đặt hạn trong ngày làm việc kế. QC kiểm lại trước khi đóng.

**Mẫu cập nhật để sao chép mỗi ngày**

| Ngày giờ | ID việc | Người | % | Trạng thái | Link PR / dữ liệu / video | Đang chờ ai | Hạn gỡ | Người kiểm và kết quả |
|---|---|---|---:|---|---|---|---|---|
| … | … | … | … | … | … | … | … | … |

## 6. Kiểm tra trước demo ngày 12/01

- [ ] **09:00 · Phong và Thái Minh** — Mở bản đồ Huế, tìm “thien mu”, lọc theo loại, khu vực, chủ đề, khoảng cách và xóa lọc. Kiểm hồ sơ, ảnh, đánh giá, nguồn, trường hợp D06 và H02 cùng tọa độ.
- [ ] **09:30 · Thái Minh** — Đếm 10 ID D và 5 ID H khác nhau. Mở từng nguồn, kiểm kỳ lễ hội, ảnh hợp quyền hoặc ghi thiếu. Không có ngày 2027 suy đoán. Chuyển kết quả đối chiếu cho Phong kiểm G1 khi từ chối GPS, chọn tay và ngừng cập nhật.
- [ ] **10:00 · Phong, Thái Minh và Vinh** — Từ xa chọn D01, chọn chủ đề, hỏi xen giữa, chuyển độ chi tiết, tiếp tục đúng bước. Bật, tạm dừng, tắt, kiểm lời mời đến muộn. Đổi phiên không lộ dữ liệu cũ.
- [ ] **10:30 · Thái Minh** — Chạy 10 câu độc lập gồm 6 câu có nguồn, 2 câu mơ hồ và 2 câu thiếu căn cứ. Ngưỡng đề xuất ≥ 9/10 đúng, cả hai câu thiếu căn cứ phải báo chưa rõ, không chấp nhận nguồn bịa.
- [ ] **11:00 · Thái Minh, Thư và Hải** — Chạy lịch 30/60 phút. Ví dụ giả lập đi thẳng 8 phút, đi vòng 14 phút, xem 10 phút thì tăng 6 phút đi và 16 phút tổng. Bỏ điểm, hủy, xác nhận, kiểm phần đã đi và đường ra. Thiếu giờ phải cảnh báo.
- [ ] **11:30 · Bách** — Khóa bản dựng. Không đưa mã chưa kiểm vào demo. **13:00–14:00** hai QC chạy lại các luồng bị ảnh hưởng trên đúng bản khóa.
- [ ] **15:00 · Vinh** — Chỉ đánh dấu hoàn thành khi 14/14 mã đạt, 15/15 hồ sơ đạt và không còn lỗi chặn, lộ dữ liệu hoặc sai nguồn nghiêm trọng. Nếu thiếu, demo riêng phần chạy được, liệt kê mã chưa đạt, người sửa và hạn kiểm lại 13/01 lúc 16:00. Không công bố tuyến thật khi chỉ có mô phỏng.
- [ ] **16:00–17:30 · Toàn đội** — Demo, nộp liên kết bản chạy, bản sao dữ liệu, ma trận kiểm thử, nhật ký lỗi và kế hoạch sprint 3. Không thay thế UAT cuối dự án bằng buổi demo nội bộ này.
