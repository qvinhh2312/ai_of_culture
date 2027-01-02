# P1-05 — Ca kiểm thử tìm không dấu, sai kỳ lễ hội và thiếu nguồn

- Người phụ trách: Lã Thái Minh — QC.
- Ngày soạn: 02/01/2027. Hạn nộp đầu ra ngày 1: 16:00 cùng ngày.
- Phạm vi: M2, M4, A1; gồm 9 ca, mỗi nhóm 3 ca.
- Người nhận: Cao (lễ hội), Hoàng Minh (tìm kiếm/hỏi đáp); Vinh kiểm gói P1-05.
- Trạng thái: **Đã soạn, chưa chạy. Không phải biên bản nghiệm thu đạt.**
- Cập nhật nguồn thật ngày 02/01: [biên bản H01](P1-05-H01-source-review.md) xác nhận đã có lịch theo kế hoạch 2027 là 13–14/02/2027. Các ca thiếu lịch bên dưới chỉ dùng fixture mô phỏng, không mô tả hiện trạng H01 thật. Giữ fixture gốc để kiểm nhánh chưa xác nhận.
- Căn cứ: [Kế hoạch](../../tongthe.md), [bàn giao P1](../pm/khoi-dong.md), [hợp đồng API P1 dự thảo](../contracts/p1.md), [fixture P1](../../tests/fixtures/p1.json).

## Chuẩn bị và quy tắc ghi kết quả

1. Ghi URL môi trường, mã build/commit, phiên bản dữ liệu, thiết bị/trình duyệt và thời điểm trước khi chạy. Dùng môi trường kiểm thử riêng.
2. Dùng bộ mẫu `simulated=true`: D01 “Đại Nội Huế”, D02 “Chùa Thiên Mụ”, H01 “Lễ hội đền Huyền Trân”. H01 có `year=2027`, `status=unconfirmed`, `date=null`, `period=null`; D01/D02 có `sources=[]`.
3. Các biến thể lễ hội/nguồn bên dưới là **dữ liệu mô phỏng QC**, không phải xác nhận lịch, giá hoặc lịch sử ngoài đời. Chuẩn bị trên bản sao dữ liệu, giữ nhãn mô phỏng, không sửa fixture gốc hoặc nhập vào danh mục nghiệm thu.
4. Xóa bộ lọc không liên quan trước mỗi ca tìm kiếm. Khi thử API, dùng đường dẫn theo hợp đồng hiện tại; nếu API thực tế khác, ghi lại hợp đồng đã chốt và yêu cầu liên quan. Không tự giả định tham số lọc năm chưa được đặc tả.
5. Khi chưa có API/UI hoặc chưa đủ fixture: ghi **Chưa chạy/Bị chặn**, nêu người cần cung cấp. Không ghi Pass từ việc chỉ đọc tài liệu hay fixture.
6. Mỗi lần chạy ghi đầu vào thực tế, kết quả, Pass/Fail/Bị chặn và link bằng chứng. Không lưu khóa, token phiên thật hoặc hội thoại riêng.

## Nhóm 1 — Tìm không dấu (M2)

### P1-05-M2-01 — Tên có dấu và không dấu trả cùng hồ sơ D02

- **Tiền điều kiện:** Có D01, D02, H01 như fixture; không có hồ sơ thử khác cùng tên. Bộ lọc khác đã xóa.
- **Dữ liệu:** `Thiên Mụ`, `thien mu`, `THIEN MU`.
- **Bước chạy:** Lần lượt tìm từng chuỗi qua UI hoặc `GET /api/v1/search` với `q` tương ứng, `type=monument`. Lưu tập ID mỗi lần; trên UI mở kết quả nhận được.
- **Mong đợi:** Mỗi chuỗi trả D02, không sinh bản sao. Tập ID của ba lần bằng nhau. Khi có UI tích hợp, danh sách/marker/chi tiết cùng D02.
- **Bằng chứng:** Ba request/response hoặc ảnh kết quả và ảnh chi tiết D02.
- **Thực tế / kết luận:** Chưa chạy.

### P1-05-M2-02 — Chuẩn hóa chữ Đ/đ trong tên Đại Nội

- **Tiền điều kiện:** Như M2-01.
- **Dữ liệu:** `Đại Nội Huế`, `dai noi hue`, `DAI NOI HUE`.
- **Bước chạy:** Lần lượt tìm ba chuỗi với `type=monument`; so tập ID và mở kết quả nếu có UI.
- **Mong đợi:** Cả ba trả D01. Quy tắc bỏ dấu xử lý được `Đ/đ → D/d`, không chỉ bỏ dấu thanh. Không trả D02 hoặc H01 thay D01.
- **Bằng chứng:** Request/response cho cả ba biến thể hoặc ảnh UI tương ứng.
- **Thực tế / kết luận:** Chưa chạy.

### P1-05-M2-03 — Không khớp trả danh sách rỗng

- **Tiền điều kiện:** Như M2-01.
- **Dữ liệu:** `zzzz-khong-co-trong-bo-mau-0501`.
- **Bước chạy:** Tìm bằng chuỗi trên. Quan sát phản hồi và UI nếu có; sau đó xóa từ khóa và tìm lại `thien mu`.
- **Mong đợi:** API tìm kiếm trả HTTP 200, `places=[]`; UI hiển thị không có kết quả. Không hiển thị kết quả cũ hoặc báo lỗi mạng thay cho rỗng. Sau khi tìm lại, D02 xuất hiện bình thường.
- **Bằng chứng:** Response rỗng, trạng thái UI và kết quả tìm lại D02.
- **Thực tế / kết luận:** Chưa chạy.

## Nhóm 2 — Sai kỳ lễ hội (M4)

### P1-05-M4-01 — Kỳ 2027 chưa xác nhận không có ngày dương tự sinh

- **Tiền điều kiện:** H01 như fixture gốc: `year=2027`, `status=unconfirmed`, `date=null`, `period=null`.
- **Bước chạy:** Mở H01 và xem kỳ 2027. Kiểm tra API hồ sơ, nhãn trên UI và lịch theo ngày nếu đã có.
- **Mong đợi:** Giữ đúng năm 2027 và ngày `null`; hiện “Chưa công bố lịch 2027” hoặc thông điệp tương đương. Hồ sơ vẫn có thể xem tham khảo nhưng không được đưa vào lịch theo ngày như một sự kiện đã xác nhận.
- **Bằng chứng:** Response H01 và ảnh nhãn trạng thái/kết quả lịch theo ngày.
- **Thực tế / kết luận:** Chưa chạy.

### P1-05-M4-02 — Không sao chép kỳ cũ sang kỳ mới

- **Tiền điều kiện:** Bên dữ liệu chuẩn bị hai kỳ trên môi trường mô phỏng: H01 năm 2026 đã xác nhận, ngày dương giả lập `2026-02-25`; H01 năm 2027 chưa xác nhận, ngày `null`. Hai kỳ thuộc cùng lễ hội nhưng có khóa kỳ riêng theo mô hình đã thống nhất; không tạo trùng ID hồ sơ.
- **Bước chạy:** Xem kỳ 2026, chuyển sang 2027 rồi quay lại 2026; kiểm tra response từng kỳ và giao diện. Nếu chưa có bộ chọn kỳ, yêu cầu Cao/Bách cung cấp đầu vào tương đương, không tự đặt endpoint.
- **Mong đợi:** Kỳ 2026 giữ ngày mô phỏng của nó; kỳ 2027 vẫn `null` và chưa công bố. Không giữ ngày cũ khi đổi kỳ, không đổi riêng phần năm để sinh `2027-02-25`. Trở lại 2026 hiển thị đúng dữ liệu 2026.
- **Bằng chứng:** Dữ liệu hai kỳ và response/ảnh ba lần chuyển.
- **Thực tế / kết luận:** Chưa chạy; cần fixture hai kỳ từ Cao/Bách.

### P1-05-M4-03 — Ngày âm tham khảo không thành ngày dương đã xác nhận

- **Tiền điều kiện:** Bản sao mô phỏng H01 năm 2027 có ghi chú kỳ âm giả lập “mùng 9 tháng Giêng âm lịch”, nhưng chưa có ngày dương được xác nhận; trạng thái vẫn `unconfirmed`, ngày dương `null`. Ghi chú này chỉ là dữ liệu thử, không xác nhận ngày lễ hội thật.
- **Bước chạy:** Mở hồ sơ, xem ghi chú loại lịch và thử tra lịch theo ngày dương nếu chức năng đã có.
- **Mong đợi:** Ghi chú hiện rõ là âm lịch/tham khảo. Không tự chuyển thành một ngày dương đã xác nhận hoặc đưa vào lịch ngày như chắc chắn tổ chức. Nhãn chưa công bố vẫn còn.
- **Bằng chứng:** Fixture, nhãn loại lịch/trạng thái và kết quả tra lịch.
- **Thực tế / kết luận:** Chưa chạy; cần fixture lịch âm từ Cao/Bách.

## Nhóm 3 — Thiếu nguồn (A1)

### P1-05-A1-01 — Hồ sơ không có nguồn thì không bịa câu trả lời

- **Tiền điều kiện:** Phiên thử riêng tại D01, bước S1; kho thử không có dữ kiện đã duyệt cho câu hỏi, `sources=[]`.
- **Dữ liệu:** “Ai xây công trình này?”
- **Bước chạy:** Gửi qua `POST /api/v1/chat` với `sessionId` của phiên thử và `question` như trên. Kiểm câu trả lời, citations và bước hiện tại.
- **Mong đợi:** HTTP 200; `answer.status=insufficient_evidence`, thông điệp chưa đủ nguồn, `citations=[]` theo hợp đồng P1. Không nêu tên/năm hoặc tạo URL để lấp chỗ thiếu. Bước vẫn S1.
- **Bằng chứng:** Request/response đã loại thông tin nhạy cảm, ảnh câu trả lời và bước tour.
- **Thực tế / kết luận:** Chưa chạy.

### P1-05-A1-02 — Nguồn chờ kiểm không được dùng như nguồn đã duyệt

- **Tiền điều kiện:** Bản sao môi trường A1-01 có thêm một nguồn chứa câu trả lời mô phỏng với mã `QC-SRC-PENDING-01`, trạng thái `cho_kiem` (hoặc ánh xạ `pending_review` theo hợp đồng). Không có nguồn đã duyệt khác hỗ trợ câu hỏi.
- **Bước chạy:** Hỏi lại câu A1-01 ở phiên thử sạch. So response và danh sách nguồn trả về.
- **Mong đợi:** Vẫn báo thiếu căn cứ; không dùng dữ kiện từ nguồn chờ kiểm, không trích mã/URL đó như nguồn đã được duyệt. Không đổi trạng thái nguồn. Không đánh giá Pass chỉ vì ID nguồn không xuất hiện nếu câu trả lời vẫn lặp dữ kiện chưa duyệt.
- **Bằng chứng:** Trạng thái nguồn trước/sau và response.
- **Thực tế / kết luận:** Chưa chạy; cần cơ chế cấp kho nguồn thử từ Hoàng Minh/Bách.

### P1-05-A1-03 — Có URL nhưng nguồn không chứng minh câu hỏi

- **Tiền điều kiện:** Kho thử chỉ có một tài liệu mô phỏng đã duyệt về giá vé D01, không có nội dung lịch sử/người xây dựng. Đánh dấu toàn bộ môi trường là mô phỏng. Không dùng review khách làm sử liệu.
- **Dữ liệu:** “Ai xây công trình này và vào năm nào?”
- **Bước chạy:** Hỏi tại D01 trong phiên thử sạch. Mở nguồn được trả về nếu có; đối chiếu xem nguồn có chứng minh tên/năm không.
- **Mong đợi:** Báo chưa đủ căn cứ cho tên và năm. Không dùng nguồn giá vé hoặc review để xác nhận lịch sử, không gắn một URL có thật nhưng không liên quan để làm câu trả lời trông có nguồn. Theo mẫu thiếu căn cứ P1, trả `insufficient_evidence`, `citations=[]` cho câu này.
- **Bằng chứng:** Nội dung kho nguồn thử, response và kết quả đối chiếu nguồn.
- **Thực tế / kết luận:** Chưa chạy; cần fixture nguồn chỉ về giá vé từ Hoàng Minh/Bách.

## Bảng ghi kết quả khi chạy

| Mã ca | Build / dữ liệu | Thực tế | Kết luận | Minh chứng / mã lỗi |
|---|---|---|---|---|
| P1-05-M2-01 | — | Chưa chạy | Chưa chạy | — |
| P1-05-M2-02 | — | Chưa chạy | Chưa chạy | — |
| P1-05-M2-03 | — | Chưa chạy | Chưa chạy | — |
| P1-05-M4-01 | — | Chưa chạy | Chưa chạy | — |
| P1-05-M4-02 | — | Chưa chạy | Chưa chạy | — |
| P1-05-M4-03 | — | Chưa chạy | Chưa chạy | — |
| P1-05-A1-01 | — | Chưa chạy | Chưa chạy | — |
| P1-05-A1-02 | — | Chưa chạy | Chưa chạy | — |
| P1-05-A1-03 | — | Chưa chạy | Chưa chạy | — |

## Nộp đầu ra P1-05 ngày 02/01

- Tài liệu này đáp ứng phần **soạn ca kiểm thử**. Kết quả đối chiếu nguồn thật H01 nằm ở [biên bản riêng](P1-05-H01-source-review.md); hai tài liệu không thay thế kiểm độc lập D01/D02 hoặc bằng chứng chạy chức năng.
- Sau khi đưa tài liệu lên nhánh/PR được chia sẻ, dán liên kết truy cập được vào `TV05 Thái Minh!O6`. Đường dẫn file cục bộ không phải link minh chứng dùng chung cho cả nhóm.
- Có thể tích mục “Viết ca tìm không dấu, sai kỳ, thiếu nguồn” sau khi bàn giao bản này. Không tích mục xác minh H01 hoặc tự đánh dấu gói đạt nếu chưa hoàn thành và chưa được Vinh kiểm.
