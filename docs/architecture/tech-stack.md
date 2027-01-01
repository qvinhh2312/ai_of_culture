# Kiến trúc kỹ thuật và Stack đề xuất — Văn Du Huế

**Trạng thái:** **ĐÃ CHỐT (01/01/2027)** — chỉ còn 2 mục mở: nhà cung cấp LLM/embedding (Hoàng Minh/Vinh) và tile provider + hạ tầng HTTPS staging (DevOps — Bách).

## 1. Kiến trúc tổng thể (Modular Monolith)

Phù hợp mục tiêu **10 ngày công (02–12/01/2027)** cho 11 thành viên và yêu cầu SRS mục 7 (*một backend nghiệp vụ, một dịch vụ AI/module AI tách biên rõ, PostgreSQL + PostGIS, bản đồ OpenStreetMap*):

```mermaid
flowchart LR
  subgraph Client["apps/web (React + TS + Vite + Leaflet)"]
    UI["Bản đồ / Hồ sơ / Lịch / Chat / G4"]
    Geo["geo.ts (tính khoảng cách client-side)"]
    API["apiClient.ts (Hải)"]
    UI --> Geo
    UI --> API
  end

  subgraph Server["apps/api (FastAPI modular monolith)"]
    Places["modules/places (Bách)"]
    Search["modules/search (Hoàng Minh)"]
    Agent["modules/agent (Hoàng Minh + Cao)"]
    Sessions["modules/sessions (Hải)"]
    Routing["modules/routing (Thư + Hải)"]
    Repo["repositories (Fixture / Postgres)"]
  end

  DB[("PostgreSQL 16 + PostGIS + pgvector\n(infra/db/init/001_schema.sql)")]
  LLM["Nhà cung cấp LLM\n(Tùy chọn, sau khi chốt ngân sách)"]

  API -->|"/api/v1 (JSON camelCase)"| Places
  API --> Search
  API --> Agent
  API --> Sessions
  API --> Routing

  Places --> Repo
  Search --> Repo
  Agent --> Repo
  Routing --> Repo
  Repo -.->|"DATA_SOURCE=postgres"| DB
  Agent -.->|"Chưa có key => insufficient_evidence"| LLM
```

**Vì sao chọn Modular Monolith thay vì Microservices ngay từ P1?**
- Đội chỉ có 2 sprint (02–12/01/2027) để demo 14 mã.
- Tách module theo ranh giới thư mục (`places`, `search`, `agent`, `sessions`, `routing`) giúp 4 nhóm BE/AI làm song song ít conflict, vẫn giữ một URL, một bộ Docker/CI, dễ debug và khôi phục.
- Khi lên P3+/sau 12/01 cần tách dịch vụ AI riêng, `modules/agent/` đã có ranh giới rõ để tách thành service độc lập.

## 2. Stack công nghệ đề xuất

| Tầng | Lựa chọn đề xuất | Lý do | Điểm cần chốt trước 05/01 |
|---|---|---|---|
| Frontend | **React + TypeScript + Vite** | Mobile-first nhanh, strict typing khớp hợp đồng API, khớp đề xuất `khoi-dong.md` | Thư viện UI (CSS thuần/Tailwind) và state manager nếu cần |
| Bản đồ | **Leaflet + OpenStreetMap tiles** | Miễn phí, ghi công `© OpenStreetMap contributors`, nhẹ trên mobile, không khóa vendor | Nhà cung cấp tile dùng cho staging/demo (OSM public có rate limit — cân nhắc MapTiler/Carto/tile cache) |
| Backend | **Python + FastAPI + Pydantic v2** | Hệ sinh thái AI/GIS mạnh, tự sinh OpenAPI `/docs`, khớp đề xuất `khoi-dong.md` | Phiên bản Python cố định trong team (3.11–3.14) |
| Database | **PostgreSQL 16 + PostGIS 3.4 + `pgvector`** | Đã chốt 01/01/2027; build từ `infra/db/Dockerfile` gồm bảng `source_chunks` với index HNSW sẵn sàng cho RAG | **TODO DevOps (Bách):** chọn nền tảng staging HTTPS (bắt buộc cho GPS `G1` trên mobile) |
| Bản đồ | **Leaflet + OpenStreetMap tiles** | Đã chốt 01/01/2027; ghi công `© OpenStreetMap contributors`, nhẹ trên mobile, không khóa vendor | **TODO DevOps (Bách):** chốt tile provider thay thế OSM public nếu cần tránh rate limit khi demo |
| AI / RAG | **Interface-first + `pgvector` ngay từ đầu** | Khi chưa có nguồn duyệt hoặc key LLM thì trả `insufficient_evidence`, không bịa nguồn | **Chờ chốt:** chọn nhà cung cấp LLM/embedding & cập nhật `EMBEDDING_DIM` (mặc định 1536) nếu khác |
| Định tuyến nội khu | **Đồ thị có hướng (DFS/exact path)** trong `modules/routing/` | Hoàn toàn tất định (deterministic), kiểm tra được 30/60 phút, lối ra `EXIT`, delta phút đi/xem | **Tạm gắn nhãn `Mô phỏng`** (`is_simulated=true` / `verification_status='simulated'`) cho tới khi xác minh thực địa |
| Nhập dữ liệu (S1–S2) | **CSV (`data/hue/`) + `validate_csv.py` + `import_csv.py`** | Chưa cần trang CMS đăng nhập trong S1–S2; chỉ nhập dòng `status='dat'` đã qua QC | Mở rộng CMS/Auth ở giai đoạn sau 12/01 |
| Nhánh Git | **Tách nhánh từ `develop`** | Theo quyết định 01/01/2027; CI chạy trên PR vào `develop` và `main` | Đảm bảo cả đội pull từ `develop` trước khi tạo `feat/<mã-gói>-...` |
| Kiểm thử & CI | **Node (`check-p1.mjs`) + pytest + TypeScript/Vite build** | Tự động hóa kiểm tra hợp đồng mỗi PR qua GitHub Actions | Quy ước E2E mobile (Playwright / test thủ công 2 kích thước 360×800 & 1366×768) |

## 3. Nguyên tắc kỹ thuật bắt buộc (từ SRS, BRD & P1 contract)

1. **Khóa định danh bất biến:** Dùng `id` (`D01`–`D10`, `H01`–`H05`, `placeId + stopId` cho nội khu). Không dùng tên hoặc tọa độ làm khóa (đặc biệt khi `D06` và `H02` trùng tọa độ).
2. **Bảo vệ dữ liệu riêng & GPS (G1 / NFR03 / NFR07):**
   - Không tự xin quyền GPS khi tải trang.
   - Khoảng cách (`radius`) tính tại `apps/web/src/lib/geo.ts`; **không gửi tọa độ GPS của khách lên server**.
   - Logging middleware không ghi query/body nhạy cảm (tọa độ khách, câu hỏi riêng, API key, token).
3. **Trung thực dữ liệu:**
   - Khi chạy dữ liệu mẫu phải có `"simulated": true` và UI hiển thị nhãn **"Mô phỏng"**.
   - `null` = chưa rõ (không coi giá thiếu là miễn phí `0đ`), `[]` = chưa có mục.
   - Lễ hội chưa xác nhận năm 2027 phải giữ `status: "unconfirmed"`, `date: null`.
   - Câu hỏi thiếu nguồn đã duyệt phải trả `insufficient_evidence` kèm `citations: []`, không dùng nhận xét khách làm sử liệu.
4. **Cách ly phiên & chặn phản hồi muộn (A2 / G4):**
   - Mỗi phiên có `sessionId` riêng, không chia sẻ lịch sử.
   - Hủy/tạm dừng/tắt hướng dẫn (G4) phải dùng `AbortController` hoặc kiểm tra version/request token ở FE để loại bỏ phản hồi đến muộn.
5. **Chuẩn API & lỗi (`/api/v1`):**
   - Trường `camelCase`, UTF-8, thời lượng tính bằng phút, múi giờ `Asia/Ho_Chi_Minh`.
   - Lỗi trả `{"error": {"code": "...", "message": "...", "traceId": "..."}}`.
