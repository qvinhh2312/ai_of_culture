# Văn Du Huế

Hai sprint đầu hướng tới bản thử trên điện thoại ngày 12/01/2027. Repo hiện có tài liệu điều phối và dữ liệu mô phỏng. Chưa có ứng dụng để chạy.

## Bắt đầu ngày 02/01

1. Mở [Bàn giao P1](https://docs.google.com/spreadsheets/d/1e-GgB4T8h6Bpwy0360ErDuLeQcyd541ns126O8okyFs/edit#gid=20270102). Bấm mã gói để tới checklist của mình. Báo ngay nếu thiếu quyền.
2. Xem [việc cần giao và người kiểm](docs/pm/khoi-dong.md). Dùng [hợp đồng API dự thảo](docs/contracts/p1.md) và [mẫu chung](tests/fixtures/p1.json) để làm song song.
3. Tạo nhánh từ main, ví dụ `git switch -c feat/P1-06-map`. Ghi mã gói vào tiêu đề PR. Nộp liên kết ở O6 và P6 trên tab cá nhân.
4. Kiểm [điều kiện bàn giao](docs/pm/kiem-tra.md). Tra [kế hoạch gốc](tongthe.md) khi cần đối chiếu phạm vi và lịch từng pha.

## Kiểm tra mẫu

Từ thư mục gốc, chạy `node tests/check-p1.mjs` với Node.js 18 trở lên. Không cần cài thư viện. Lệnh kiểm tra tính nhất quán của mẫu, chưa kiểm chứng dữ liệu thực địa.

Bách bổ sung lệnh cài đặt, cấu hình mẫu, nhập dữ liệu, chạy ứng dụng và khôi phục khi chốt stack. Không đưa tệp .env thật, khóa API, vị trí khách hoặc lịch sử trò chuyện riêng vào Git.
