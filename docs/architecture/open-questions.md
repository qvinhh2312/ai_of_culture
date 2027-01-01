# Quyết định đã chốt & Đầu mục còn mở (Cập nhật 01/01/2027)

## 1. Quyết định đã chốt

| Hạng mục | Quyết định | Ảnh hưởng triển khai |
|---|---|---|
| **Phạm vi S1–S2** | Lấy **Huế — 14 mã (`M1–M4`, `G1–G4`, `A1–A3`, `L1–L3`), 10 di tích (`D01–D10`) + 5 lễ hội (`H01–H05`), demo 12/01/2027** làm phạm vi chính thức. | Dời lập lịch thành phố, 3D/360°, nhận xét/yêu thích, tài khoản biên tập/duyệt, gói thử 49k sang giai đoạn sau 12/01 (`13/01–02/02/2027`). |
| **Tech stack** | **React + TypeScript + Vite + Leaflet**, **FastAPI (Python)**, **PostgreSQL 16 + PostGIS 3.4**. | Giữ cấu trúc `apps/web`, `apps/api`, `infra/db`. |
| **Vector DB / RAG** | Dùng **`pgvector` ngay từ đầu**. | Đã thêm `infra/db/Dockerfile` cài `postgresql-16-pgvector`, bảng `source_chunks` kèm index HNSW trong `001_schema.sql`, và gói `pgvector` trong `requirements.txt`. |
| **Nhập dữ liệu S1–S2** | Nhập qua **CSV (`data/hue/`) + `validate_csv.py` + `import_csv.py`**, chưa làm CMS đăng nhập. | Chỉ nhập dòng `status='dat'` đã qua kiểm độc lập QC. |
| **Nhánh Git** | Tách nhánh feature từ **`develop`**. | Tên nhánh: `feat/<Mã-gói>-<mô-tả>`. |
| **Tuyến nội khu `D01`** | Tạm gắn nhãn **Mô phỏng** (`is_simulated=true`, `verification_status='simulated'`) vì chưa có dữ liệu thực địa đã kiểm chứng. | UI hiển thị nhãn `Mô phỏng`; không công bố là tuyến thực tế khi chưa khảo sát/xác minh. |

## 2. Chênh lệch còn cần đồng bộ tài liệu (BRD/SRS v1.1)

- BRD/SRS gốc ngày 30/12/2026 còn ghi **Hà Nội (Văn Miếu – Quốc Tử Giám)** và endpoint `/trips/plan|replan|confirm`. Tú (BA) + Vinh (PM) cập nhật lại BRD/SRS v1.1 theo **Huế (14 mã)** và chuẩn API [p1.md](../contracts/p1.md) khi khóa đặc tả ngày 02/01.
- Một số dòng trong `README.md`/`khoi-dong.md` cũ từng nhắc tạo nhánh từ `main` — chuẩn mới là **`develop`**.

## 3. Đầu mục còn mở (ghi chú theo dõi)

1. **Nhà cung cấp API AI / LLM & ngân sách** *(tạm để sau — Hoàng Minh & Vinh)*: Chốt provider (Gemini / OpenAI / Anthropic / local), model embedding và kích thước vector `EMBEDDING_DIM` (mặc định `1536` trong `001_schema.sql` và `.env.example`). Trong lúc chờ, `POST /api/v1/chat` giữ hành vi an toàn trả `insufficient_evidence`.
2. **Hạ tầng DevOps — Tile bản đồ & HTTPS staging** *(TODO DevOps — Bách TV10)*:
   - Chọn **tile provider** ổn định cho OpenStreetMap khi demo nhiều thiết bị (tránh rate limit `tile.openstreetmap.org`).
   - Dựng **URL staging có HTTPS** trước cuối ngày **03/01/2027** để trình duyệt di động cho phép xin quyền GPS (`G1`).
