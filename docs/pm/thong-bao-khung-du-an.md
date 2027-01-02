# 📢 THÔNG BÁO: Khung dự án & Khung kỹ thuật Văn Du Huế (Cập nhật 01/01/2027)

Chào cả team 👋
Khung dự án và khung kỹ thuật đã được dựng xong trên nhánh **`develop`** để 11 thành viên pull về và bắt đầu **P1 (02/01–03/01/2027)** song song ngay lập tức.

---

## 1. Các quyết định đã chốt (01/01/2027)
- **Phạm vi S1–S2 (demo 12/01/2027 16:00):** **Huế — 14 mã** (`M1–M4`, `G1–G4`, `A1–A3`, `L1–L3`), **10 di tích (`D01–D10`) + 5 lễ hội (`H01–H05`)**. Các hạng mục BRD/SRS mở rộng (lập lịch thành phố, 3D/360°, nhận xét/yêu thích, CMS đăng nhập, gói 49k) dời sang sau **12/01** (`13/01–02/02/2027`).
- **Tech stack:**
  - **Frontend:** `React + TypeScript + Vite + Leaflet` (mobile-first, OpenStreetMap)
  - **Backend:** `FastAPI (Python 3.11+)` — kiến trúc modular monolith
  - **Database:** `PostgreSQL 16 + PostGIS 3.4 + pgvector` (dùng `pgvector` ngay cho RAG)
- **Nhập dữ liệu S1–S2:** qua **CSV UTF-8 (`data/hue/`)** + script kiểm tra/nhập (`validate_csv.py`, `import_csv.py`), **chưa làm CMS đăng nhập**. Chỉ dòng `status='dat'` đã qua QC mới được nhập.
- **Nhánh Git:** **tách nhánh feature từ `develop`** theo mẫu `feat/<Mã-gói>-<mô-tả>` (vd: `feat/P1-06-map`).
- **Tuyến nội khu `D01`:** tạm gắn nhãn **`Mô phỏng`** (`is_simulated=true`, `verification_status='simulated'`) cho tới khi xác minh thực địa.

---

## 2. Cấu trúc thư mục repo
```text
apps/
  api/          # FastAPI modular monolith (places, search, agent, sessions, routing)
  web/          # React + TS + Vite + Leaflet (mobile-first)
data/hue/       # 7 mẫu CSV UTF-8 (places, festivals, sources, media, stops, edges, qa)
infra/db/       # Dockerfile (PostGIS + pgvector) & schema SQL (001_schema.sql)
docs/
  architecture/ # tech-stack.md, module-ownership.md, open-questions.md
  contracts/    # p1.md (hợp đồng API /api/v1)
  pm/           # khoi-dong.md, kiem-tra.md, thong-bao-khung-du-an.md
  qa/           # Biên bản kiểm thử (KHÔNG đưa đáp án QC độc lập lên Git)
tests/          # Fixture p1.json & check-p1.mjs
docker-compose.yml
.env.example
.github/workflows/ci.yml
```

---

## 3. Phân vùng sở hữu (làm song song ít conflict)
- **Vinh (TV01 · PM):** `docs/pm/`, `docs/architecture/open-questions.md`, NT `A3`
- **Công (TV02 · AI/Data):** `data/hue/places.csv`, `stops.csv` (mô tả D01), `sources.csv` (D), `media.csv`
- **Phong (TV03 · QC):** `docs/qa/`, kiểm độc lập `H01–H05`, NT `M1, M3, G1, G3, G4, L2`
- **Tú (TV04 · BA/FE):** `apps/web/src/features/places/`, `agent/`, `guidance/`, rà SRS/`docs/contracts/`
- **Thái Minh (TV05 · QC):** `docs/qa/`, kiểm độc lập `D01–D10`, NT `M2, M4, G2, A1, A2, L1, L3` *(đáp án độc lập lưu riêng ngoài Git)*
- **Sơn (TV06 · FE):** `apps/web/src/features/map/`, `src/lib/geo.ts`, `src/App.tsx`
- **Hoàng Minh (TV07 · AI/BE):** `apps/api/app/modules/search/`, `modules/agent/`, `core/normalization.py`
- **Cao (TV08 · AI/Data):** `data/hue/festivals.csv`, `qa.csv`, `sources.csv` (H), cấu hình A3
- **Thư (TV09 · AI/BE):** `apps/api/app/modules/routing/planner.py`, `data/hue/edges.csv`
- **Bách (TV10 · BE/DevOps):** `apps/api/app/modules/places/`, `core/`, `repositories/`, `scripts/validate_csv.py`, `infra/`, `docker-compose.yml`, CI
- **Hải (TV11 · FE/BE):** `apps/api/app/modules/sessions/`, `modules/routing/router.py`, `apps/web/src/lib/apiClient.ts`, `features/itinerary/`

---

## 4. Cách chạy nhanh ở máy cá nhân (chưa cần DB/API key ở P1)
```bash
git checkout develop && git pull
cp .env.example .env
```
**Backend (`apps/api`):**
```bash
cd apps/api
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1 | macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8000
```
→ Docs API: `http://localhost:8000/docs` · Health: `GET /api/v1/health`

**Frontend (`apps/web`):**
```bash
cd apps/web
npm install
npm run dev
```
→ Mở: `http://localhost:5173` (tự proxy `/api` về `:8000`)

**Database PostgreSQL + PostGIS + `pgvector` (hoặc full stack):**
```bash
docker compose up -d --build db   # Chỉ bật DB kèm schema & pgvector
docker compose up --build         # Chạy đồng bộ db + api (8000) + web (8080)
```

**Lệnh tự kiểm trước khi mở PR:**
```bash
node tests/check-p1.mjs
python apps/api/app/scripts/validate_csv.py data/hue
python apps/api/app/scripts/import_csv.py data/hue --dry-run
pytest apps/api/tests
```

---

## 5. Quy tắc bắt buộc & 2 mục đang mở
- **Quyền riêng tư & an toàn:** KHÔNG commit `.env` thật, API key, tọa độ GPS khách hoặc lịch sử chat riêng. Khoảng cách tính ở client (`geo.ts`), không gửi GPS khách lên server.
- **Mục mở 1 — AI/LLM:** Chưa chốt nhà cung cấp LLM/embedding & `EMBEDDING_DIM` (mặc định `1536` trong `001_schema.sql`). Tạm thời `/api/v1/chat` trả `insufficient_evidence` khi chưa có nguồn duyệt/key.
- **Mục mở 2 — DevOps (Bách — TV10):**
  - Chọn **tile provider** ổn định thay OSM public nếu cần tránh rate limit khi demo nhiều máy.
  - Dựng **URL staging có HTTPS** trước cuối ngày **03/01/2027** để trình duyệt mobile cho phép xin quyền GPS (`G1`).

---

✅ **Trạng thái kiểm tra khung (01/01/2027):** `check-p1.mjs` PASS · `validate_csv.py` PASS · `import_csv.py --dry-run` PASS · `pytest` 6/6 PASS · `docker compose config` PASS · `apps/web` `typecheck` & `build` PASS.

Mọi người pull `develop` về chạy thử trước 08:30 ngày **02/01**, vướng gì báo ngay trên Discord hoặc tab **Vướng mắc** trên Google Sheets nhé!
