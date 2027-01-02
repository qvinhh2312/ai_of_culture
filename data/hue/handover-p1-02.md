# Bàn giao P1-02 — Dữ liệu D01, D02, Nguồn, Ảnh & Điểm dừng nội khu D01

- **Người phụ trách:** Nguyễn Thành Công (`TV02 · AI/Data`)
- **Nhánh Git:** `feat/P1-02-d01-d02-data` (tách từ `develop`)
- **Ngày tạo:** `02/01/2027`
- **Trạng thái dữ liệu:** `cho_kiem` (đã gửi chờ kiểm độc lập, **chưa chuyển `dat`** trước khi QC ký duyệt)
- **Người kiểm:**
  - `places.csv` (`D01`, `D02`) & `sources.csv` (`SRC-D01-*`, `SRC-D02-*`): **Lã Thái Minh** (hạn kiểm `03/01 15:00`)
  - `media.csv` (`MED-D01-01`, `MED-D02-01`) & `stops.csv` (`D01: S1–S5, EXIT`): **Trịnh Tuấn Phong**

---

## 1. Danh sách tệp bàn giao

| Tệp | Nội dung chính | Bên nhận |
|---|---|---|
| [`places.csv`](places.csv) | 2 hồ sơ di tích đợt 1: **`D01` Đại Nội Huế** và **`D02` Chùa Thiên Mụ** | Bách, Sơn, Tú, Hoàng Minh, Thái Minh |
| [`sources.csv`](sources.csv) | 12 nguồn tham chiếu (`SRC-D01-01..09`, `SRC-D02-01..03`) có trích đoạn rõ ràng | Hoàng Minh, Thái Minh, Phong |
| [`media.csv`](media.csv) | 2 ảnh Wikimedia Commons đã xác minh giấy phép (`CC BY 4.0`, `CC BY-SA 3.0`) và tác giả | Sơn, Tú, Phong |
| [`stops.csv`](stops.csv) | 5 điểm dừng nội khu `D01` (`S1–S5`) + `EXIT` có nội dung lịch sử/kiến trúc, `next_stop_id`, `invite_prompt` | Hải, Thư, Tú, Phong |
| [`samples/p1-02-d01-d02.json`](samples/p1-02-d01-d02.json) | Mẫu JSON camelCase bám sát [`docs/contracts/p1.md`](../../docs/contracts/p1.md) để team nối ngay lúc `11:30` | Bách, Sơn, Tú, Hoàng Minh |

---

## 2. Xác minh tiêu chí M3, L2 và việc bổ sung dòng 49

- **Nhận xét rỗng (không bịa điểm sao):** trong `samples/p1-02-d01-d02.json`, cả `D01` và `D02` đều có `"reviews": []`. Tú cần hiển thị trạng thái *"Chưa có nhận xét"* và không tự sinh điểm sao.
- **Quyền ảnh & nguồn ảnh:**
  - `MED-D01-01` — `CC BY 4.0`, tác giả **Supanut Arunoprayote** (`Meridian_Gate,_Hue_(I).jpg`, HTTP 200).
  - `MED-D02-01` — `CC BY-SA 3.0`, tác giả **CEphoto, Uwe Aranas** (`Hue_Vietnam_Thien-Mu-Temple-and-Pagoda-01.jpg`, HTTP 200).
- **ID điểm dừng D01:** `S1` (Ngọ Môn) → `S2` (Điện Thái Hòa) → `S3` (Hiển Lâm Các) → `S4` (Thế Miếu) → `S5` (Cửu Đỉnh) → `EXIT` (Lối ra cổng Ngọ Môn). Đã sẵn sàng làm đầu vào sớm cho `P2-02` và `edges.csv` (`P2-09` — Đỗ Anh Thư).
- **Phân tách `ticket_fee_vnd`:** `D01 = 200000` (người lớn, áp dụng từ `02/06/2026` theo [hueworldheritage.org.vn](https://hueworldheritage.org.vn/Thong-tin-tham-quan/Gia-ve)); `D02 = 0` (đã xác nhận miễn phí vé vào cổng, khác với `NULL` = chưa rõ).

---

## 3. Điểm cần thống nhất nhanh lúc `11:30` ngày `02/01`

1. **`type` của `D02` (Chùa Thiên Mụ):** Hiện đang đặt **`monument`** để khớp [`tests/fixtures/p1.json`](../../tests/fixtures/p1.json) và ví dụ `GET /search?q=thien%20mu&type=monument` trong [`docs/contracts/p1.md`](../../docs/contracts/p1.md). Nếu Bách & Hoàng Minh muốn chuyển sang **`pagoda`** (đã có trong `001_schema.sql`), cần cập nhật đồng bộ `places.csv`, `p1.json`, `docs/contracts/p1.md` và bộ lọc `M2`.
2. **Định dạng mảng trong CSV (`alt_names`, `topics`):** Đang dùng dấu chấm phẩy `;` (ví dụ `history;architecture`) để không xung đột dấu phẩy CSV. Bách xác nhận lại khi viết bộ nạp PostgreSQL (`import_csv.py --apply`).
3. **Link bài chi tiết cho nguồn `D02`:** `SRC-D02-01` (`https://dsvh.gov.vn/`) và `SRC-D02-02` (`https://baotanglichsu.vn/`) hiện trỏ về cổng chính thức (HTTP 200); sẽ bổ sung URL bài chuyên khảo chi tiết khi Lã Thái Minh rà soát đợt 1.
4. **Kiểm `SRC-D01-09` (UNESCO Ref. 678):** `https://whc.unesco.org/en/list/678/` trả `403` với HEAD request tự động — QC vui lòng mở xác nhận bằng trình duyệt.
5. **Tệp `tests/fixtures/p1.json` không bị sửa** để không ảnh hưởng `check-p1.mjs` và luồng giả lập `S1 → S2 → EXIT` của team; khi tích hợp dữ liệu thật sau QC duyệt, Bách nạp từ `data/hue/*.csv`.

---

## 4. Cập nhật cần làm trên Google Sheets sau khi gửi PR

- **Tab `TV02 Công`:**
  - Tích `A26` (`10:30 giao D01 có nguồn và quyền ảnh`) và `A27` (`Thêm nhận xét trống và ID điểm dừng`)
  - Dán link PR/commit vào **`O6`** (minh chứng ngày 1, hạn `02/01 16:00`)
  - Dòng 49 (việc bổ sung): đổi trạng thái sang `Chờ kiểm` khi Tú xác nhận mở được `D01` với `reviews: []`
  - Ngày `03/01`: sau khi nộp `D01–D02` lúc `11:30` và sửa xong phản hồi của Lã Thái Minh, tích `A28`, `A29` và dán link vào **`P6`**
- **Tab `Dữ liệu`:**
  - Hàng 5 (`D01`) & Hàng 6 (`D02`): điền URL nguồn, ảnh/quyền, tọa độ và đổi trạng thái sang **`Chờ kiểm`** để Lã Thái Minh kiểm trước `03/01 15:00`
