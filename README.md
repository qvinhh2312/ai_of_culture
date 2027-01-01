# Văn Du Huế

Hai sprint đầu (**02/01–12/01/2027**) hướng tới bản thử trên điện thoại cho **14 mã yêu cầu** (`M1–M4`, `G1–G4`, `A1–A3`, `L1–L3`) với **10 di tích** (`D01–D10`) và **5 lễ hội** (`H01–H05`). Hạn cuối toàn dự án: **02/02/2027**.

Repo hiện đã có **khung dự án & khung kỹ thuật đã chốt (01/01/2027)**: **React + TypeScript + Vite + Leaflet**, **FastAPI**, **PostgreSQL 16 + PostGIS + `pgvector`**. Mặc định chạy chế độ mẫu `DATA_SOURCE=fixture` (`simulated: true`); tuyến nội khu `D01` tạm gắn nhãn **Mô phỏng** cho tới khi xác minh thực địa.

## Bắt đầu ngày 02/01

1. Mở [Bàn giao P1](https://docs.google.com/spreadsheets/d/1e-GgB4T8h6Bpwy0360ErDuLeQcyd541ns126O8okyFs/edit#gid=20270102). Bấm mã gói để tới checklist cá nhân.
2. Đọc [khung kiến trúc & stack](docs/architecture/tech-stack.md), [phân công sở hữu 11 thành viên](docs/architecture/module-ownership.md) và [quyết định đã chốt & mục còn mở](docs/architecture/open-questions.md).
3. Xem [việc cần giao và người kiểm](docs/pm/khoi-dong.md), [hợp đồng API P1](docs/contracts/p1.md) và [mẫu chung](tests/fixtures/p1.json).
4. **Tạo nhánh từ `develop`** theo mẫu `feat/P1-06-map`. Ghi mã gói vào tiêu đề PR. Nộp liên kết ở `O6` và `P6` trên tab cá nhân.
5. Kiểm [điều kiện bàn giao](docs/pm/kiem-tra.md) và tra [kế hoạch gốc](tongthe.md) khi cần đối chiếu.

## Cấu trúc thư mục

```text
apps/
  api/          # FastAPI modular monolith (places, search, agent, sessions, routing)
  web/          # React + TypeScript + Vite + Leaflet (mobile-first)
data/hue/       # Mẫu CSV UTF-8 (places, festivals, sources, media, stops, edges, qa)
infra/db/       # Dockerfile (PostGIS + pgvector) & schema SQL (001_schema.sql)
docs/
  architecture/ # Stack, phân công module, câu hỏi mở & chênh lệch BRD/SRS vs Sprint
  contracts/    # Hợp đồng API P1
  pm/           # Tài liệu điều phối & kiểm tra mốc PM
  qa/           # Biên bản kiểm thử (không lưu đáp án QC độc lập vào Git)
tests/          # Fixture p1.json & script kiểm tra tính nhất quán
```

## Cài đặt và chạy cục bộ (không cần DB/LLM ở P1)

Sao chép cấu hình mẫu:

```bash
cp .env.example .env
```

### 1. Backend (`apps/api`)

```bash
cd apps/api
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux:        source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8000
```

Mở tài liệu API tự động tại `http://localhost:8000/docs`. Health check: `GET /api/v1/health`.

### 2. Frontend (`apps/web`)

```bash
cd apps/web
npm install
npm run dev
```

Mở ứng dụng tại `http://localhost:5173`. Vite tự proxy `/api` về `http://localhost:8000`.

### 3. PostgreSQL + PostGIS + pgvector (hoặc chạy full stack bằng Docker)

```bash
docker compose up -d --build db  # Bật DB Postgres 16 + PostGIS + pgvector kèm schema
docker compose up --build        # Chạy đồng bộ db + api (8000) + web (8080)
```

> **Ghi chú DevOps (Bách — TV10):** Còn mở 2 hạng mục hạ tầng gồm chọn **tile provider** ổn định cho OpenStreetMap và dựng **URL staging có HTTPS** để trình duyệt di động cấp quyền GPS (`G1`). Xem chi tiết tại [open-questions.md](docs/architecture/open-questions.md).

## Kiểm tra tự động

Từ thư mục gốc repo:

```bash
node tests/check-p1.mjs                                        # Kiểm tính nhất quán mẫu P1
python apps/api/app/scripts/validate_csv.py data/hue           # Kiểm header/ID/tọa độ CSV
python apps/api/app/scripts/import_csv.py data/hue --dry-run   # Đếm dòng status='dat' sẵn sàng nhập DB
pytest apps/api/tests                                          # Kiểm hợp đồng API, tìm không dấu, tuyến 8/24/10, privacy log
```

> **Bảo mật & riêng tư:** Không đưa tệp `.env` thật, khóa API, vị trí GPS khách hoặc lịch sử trò chuyện riêng vào Git. Khoảng cách được tính phía client (`apps/web/src/lib/geo.ts`), không gửi tọa độ GPS của khách lên server.
