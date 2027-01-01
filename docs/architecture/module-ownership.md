# Phân công sở hữu module cho 11 thành viên

Tài liệu này ánh xạ trực tiếp từ bảng Sprint (`tongthe.md` + Google Sheet) sang thư mục code và dữ liệu trong repo để tránh xung đột khi làm song song.

| TV | Thành viên | Vai trò | Chủ trì / Nghiệm thu | Thư mục / Tệp sở hữu chính |
|---|---|---|---|---|
| TV01 | Tào Quang Vinh | PM | NT: `A3` | `docs/pm/`, `docs/architecture/open-questions.md`, điều phối PR/phạm vi |
| TV02 | Nguyễn Thành Công | AI/Data | Chủ trì: `M3, G3, L2` | `data/hue/places.csv`, `data/hue/stops.csv` (mô tả D01), `data/hue/sources.csv` (di tích), `data/hue/media.csv` |
| TV03 | Trịnh Tuấn Phong | QC | NT: `M1, M3, G1, G3, G4, L2` | `docs/qa/`, kiểm độc lập `H01`–`H05`, hồi quy mobile/desktop |
| TV04 | Trần Minh Tú | BA/FE | Chủ trì: `G4` | `apps/web/src/features/places/`, `apps/web/src/features/agent/`, `apps/web/src/features/guidance/` (UI/luồng), `docs/contracts/` (rà SRS) |
| TV05 | Lã Thái Minh | QC | NT: `M2, M4, G2, A1, A2, L1, L3` | `docs/qa/`, kiểm độc lập `D01`–`D10`, bộ câu hỏi đáp án độc lập (lưu riêng ngoài repo cho tới khi kết thúc kiểm thử) |
| TV06 | Đào Đức Sơn | FE | Chủ trì: `M1, G1, G4` | `apps/web/src/features/map/`, `apps/web/src/lib/geo.ts`, `apps/web/src/App.tsx` (bảng kéo mobile, zoom, sự kiện G4) |
| TV07 | Đặng Khắc Hoàng Minh | AI/BE | Chủ trì: `M2, A1, A3` | `apps/api/app/modules/search/`, `apps/api/app/modules/agent/`, `apps/api/app/core/normalization.py` |
| TV08 | Phùng Văn Thanh Cao | AI/Data | Chủ trì: `M4, G3, A3` | `data/hue/festivals.csv`, `data/hue/qa.csv`, `data/hue/sources.csv` (lễ hội), cấu hình chủ đề/độ sâu A3 |
| TV09 | Đỗ Anh Thư | AI/BE | Chủ trì: `G2, A2, L1` | `apps/api/app/modules/routing/planner.py`, `data/hue/edges.csv` |
| TV10 | Nguyễn Ngọc Bách | BE/DevOps | Chủ trì: `G1` | `apps/api/app/modules/places/`, `apps/api/app/core/`, `apps/api/app/repositories/`, `apps/api/app/scripts/validate_csv.py`, `infra/`, `docker-compose.yml`, `.github/workflows/ci.yml` |
| TV11 | Trần Thanh Hải | FE/BE | Chủ trì: `G2, A2, L3` | `apps/api/app/modules/sessions/`, `apps/api/app/modules/routing/router.py`, `apps/web/src/lib/apiClient.ts`, `apps/web/src/features/itinerary/` |

## Quy ước nhánh & PR

- **Tách nhánh feature từ `develop`** (đã chốt ngày 01/01/2027).
- Tên nhánh: `feat/<Mã-gói>-<mô-tả-ngắn>`, ví dụ `feat/P1-06-map`.
- Tiêu đề PR bắt đầu bằng mã gói: `[P1-06] Dựng bản đồ Huế bằng Leaflet`.
- Không đưa `.env` thật, khóa API, vị trí GPS khách hoặc nội dung hội thoại riêng vào Git.
