# Dữ liệu Huế (`data/hue/`)

Các tệp CSV dùng mã hóa **UTF-8**, ID bất biến và trạng thái duyệt:
`nhap` | `cho_kiem` | `dat` | `tra_lai`

> Chỉ các dòng có trạng thái **`dat`** và có **nguồn có thẩm quyền** mới được Bách nhập vào API/DB và tính vào chỉ tiêu nghiệm thu (10 di tích `D01–D10` + 5 lễ hội `H01–H05`).
> **Lưu ý:** Không tự điền dữ liệu chưa kiểm chứng hoặc suy đoán lịch lễ hội năm 2027.

## Danh mục tệp và người phụ trách

| Tệp | Nội dung | Soạn | Kiểm độc lập |
|---|---|---|---|
| `places.csv` | 10 di tích `D01–D10` (M1, M2, M3) | Công | Thái Minh |
| `festivals.csv` | 5 lễ hội `H01–H05`, tách kỳ thường lệ khỏi trạng thái công bố lịch 2027 (M4) | Cao | Phong |
| `sources.csv` | Nguồn có thẩm quyền, đơn vị phát hành, ngày kiểm tra | Công, Cao | Thái Minh, Phong |
| `media.csv` | Ảnh biên tập sẵn, chú thích, tác giả, quyền sử dụng (thiếu quyền thì không xuất bản) | Công, Cao (Phong hỗ trợ) | Phong |
| `stops.csv` | 5 điểm dừng nội khu `D01` (Ngọ Môn, Điện Thái Hòa, Hiển Lâm Các, Thế Miếu, Cửu Đỉnh) + `EXIT` | Công | Phong |
| `edges.csv` | Cạnh đi bộ có hướng giữa các điểm dừng `D01`, phút đi, trạng thái xác minh (`verified`/`simulated`) | Thư | Thái Minh |
| `qa.csv` | 20 câu hỏi mẫu theo chủ đề/độ sâu để nhóm AI/BE tự kiểm (`A1`, `A3`) | Cao | Thái Minh (bộ đáp án độc lập lưu riêng!) |

## Lịch nộp 4 đợt

- **Đợt 1 (03/01 · 11:30 nộp, 15:00 kiểm):** `D01`, `D02`, `H01`
- **Đợt 2 (05/01 · 11:30 nộp, 15:00 kiểm):** `D03`, `D04`, `D05`, `H02`, `stops.csv`, `edges.csv`
- **Đợt 3 (07/01 · 11:30 nộp, 15:00 kiểm):** `D06`, `D07`, `D08`, `H03`, `H04`
- **Đợt 4 (09/01 · 11:30 nộp, 15:00 kiểm):** `D09`, `D10`, `H05`

Kiểm tra định dạng trước khi nhập DB:
```bash
python apps/api/app/scripts/validate_csv.py data/hue
```
