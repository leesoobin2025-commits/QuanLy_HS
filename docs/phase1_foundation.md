# Ghi chú lịch sử – Giai đoạn 1: Foundation

Tài liệu này ghi lại mục tiêu ban đầu khi dựng Flask application factory. Dự án hiện đã đi qua giai đoạn foundation và có thêm Models, DAO, Services, Controllers, giao diện, xác thực và migration. Vì vậy, nội dung bên dưới chỉ dùng để tham khảo lịch sử, không phải mô tả trạng thái hiện tại.

## Các thành phần nền tảng

- `run.py`: entry point để chạy chương trình.
- `app/__init__.py`: Application Factory, khởi tạo Flask và lắp các thành phần.
- `app/config.py`: cấu hình tập trung, mặc định dùng SQLite.
- `app/extensions.py`: khai báo extension object dùng chung.
- `app/controllers/`: Blueprint theo phân hệ nghiệp vụ.
- `app/models/`: SQLAlchemy models.
- `app/dao/`: truy vấn dữ liệu.
- `app/services/`: quy tắc nghiệp vụ.
- `tests/`: kiểm thử.
- `docs/business_scope.md`: baseline phạm vi và quy tắc nghiệp vụ.

## Lệnh chạy môi trường phát triển

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python run.py
```

Chọn Python interpreter tại `.venv\Scripts\python.exe` trong VS Code.
