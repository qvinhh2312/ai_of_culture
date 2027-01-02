# Bằng chứng tra nguồn H01 — P1-05 ngày 02/01/2027

Các tệp này là bằng chứng nghiên cứu nguồn công khai, không phải ảnh chụp kết quả chạy ứng dụng.

| Tệp | Nguồn / cách tạo | Vị trí cần kiểm |
|---|---|---|
| [H01-KH730-2027-phu-luc.pdf](H01-KH730-2027-phu-luc.pdf) | Tải ngày 02/01/2027 từ [cổng thông tin thành phố Huế](https://hue.gov.vn/Portals/0/Uploads/VBPL/Nam2026/Thang12/00.00.H57-730-KH-UBND-2026-PL3_signed.pdf), giữ nguyên nội dung tệp | Trang 1 xác định phụ lục KH 730/KH-UBND ngày 24/12/2026; trang 2, mục 13 ghi Huyền Trân năm 2027 |
| [H01-KH730-page2.png](H01-KH730-page2.png) | Render toàn trang 2 của PDF trên bằng PDFium, tỷ lệ 1.5; không cắt hoặc chỉnh sửa nội dung | Mục 13 ở cuối trang: ngày 13–14/02/2027, mùng 8–9 tháng Giêng, Trung tâm Văn hóa Huyền Trân |

Đã đọc đủ 10 trang của PDF bằng bộ đọc và kiểm trực quan trang 2. Chưa kiểm chữ ký điện tử bằng công cụ xác thực chữ ký.

Nguồn kỳ 2026 được dẫn trực tiếp trong [biên bản đối chiếu](../P1-05-H01-source-review.md); không có ảnh chương trình 2026 trong bộ bằng chứng này.

## SHA-256 của tệp bàn giao

```text
1A0A622797B72143A987BF6C1112EE63B813288F705338AFEDD2DF2BA92EBA6A  H01-KH730-2027-phu-luc.pdf
FA91271DF245CEE788011A8F270DFD51E8B01B4F77DDB361858E6BD635FC0CCF  H01-KH730-page2.png
```

Đối chiếu lại trên PowerShell:

```powershell
Get-FileHash docs/qa/evidence/H01-KH730-2027-phu-luc.pdf,docs/qa/evidence/H01-KH730-page2.png -Algorithm SHA256
```

Xem [bộ ca kiểm thử](../P1-05-test-cases.md). Tất cả ca chức năng đang ở trạng thái **Chưa chạy**. Bằng chứng ngày 2027 không làm thay đổi fixture mô phỏng thiếu lịch dùng cho ca âm tính.
