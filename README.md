# Hệ thống quản lý học sinh (QuanLy_HS)

Ứng dụng quản lý học sinh xây dựng bằng Flask theo mô hình phân lớp Controller – Service – DAO – Model. Database sử dụng **SQLite**.

## 1. Công nghệ

- Python 3.10+
- Flask và Flask-SQLAlchemy
- Flask-Migrate / Alembic
- Flask-Login và Flask-WTF (CSRF)
- SQLite
- openpyxl (xuất Excel)

## 2. Cấu trúc thư mục

| Thư mục | Trách nhiệm |
|---|---|
| `app/controllers/` | Nhận HTTP request, kiểm tra dữ liệu đầu vào cơ bản, gọi Service và trả response/render template. |
| `app/services/` | Xử lý nghiệp vụ, kiểm tra quy tắc, điều phối DAO và transaction. |
| `app/dao/` | Đóng gói truy vấn đọc/ghi dữ liệu; không xử lý nghiệp vụ hoặc render giao diện. |
| `app/models/` | Định nghĩa bảng, cột, khóa ngoại và quan hệ SQLAlchemy. |
| `app/templates/` | Giao diện Jinja2, chia theo từng phân hệ nghiệp vụ. |
| `app/static/` | CSS, JavaScript và hình ảnh tĩnh. |
| `migrations/` | Lịch sử migration schema do Flask-Migrate/Alembic quản lý. |
| `database/` | Tài liệu và dữ liệu liên quan đến database; SQLite tạo file tự động, schema được tạo bằng migration. |
| `docs/` | Đặc tả nghiệp vụ, kiến trúc và ghi chú triển khai. |
| `tests/` | Kiểm thử app factory, xác thực, service và quy tắc nghiệp vụ. |

Luồng xử lý chính:

```text
HTTP Request
    -> Controller
        -> Service
            -> DAO
                -> SQLAlchemy Model
                    -> SQLite
        <- kết quả nghiệp vụ
    <- HTTP Response / Jinja Template
```

Controller không nên chứa truy vấn SQL hoặc thuật toán nghiệp vụ. DAO không quyết định một thao tác có hợp lệ theo quy định hay không; phần đó thuộc Service.

## 3. Cài đặt trên Windows

Mở terminal tại thư mục dự án:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python run.py
```

Nếu PowerShell chặn kích hoạt môi trường ảo, có thể chạy trực tiếp:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

Mở `http://127.0.0.1:5000`.

## 4. Khởi tạo SQLite và migration

Mặc định, cấu hình:

```env
DATABASE_URL=sqlite:///school.db
```

Với Flask-SQLAlchemy, đường dẫn tương đối này tạo file database tại `instance/school.db`. Thư mục `instance/` được tạo bởi application factory. Không cần chạy MySQL Workbench, không cần tạo database thủ công và không cần cài PyMySQL.

Sau khi cài dependencies:

```powershell
flask --app run.py db upgrade
```

Nếu schema model vừa thay đổi và chưa có migration tương ứng:

```powershell
flask --app run.py db migrate -m "describe schema change"
flask --app run.py db upgrade
```

Tạo dữ liệu nền cho khối và quy định:

```powershell
flask --app run.py seed-person1
```

Chi tiết về SQLite và migration: `database/README.md`.

## 5. Tài khoản và đăng nhập

Ứng dụng yêu cầu đăng nhập trước khi truy cập các chức năng nghiệp vụ. Không mở đăng ký công khai.

1. Sau khi chạy migration, tạo tài khoản quản trị đầu tiên:

   ```powershell
   flask --app run.py create-admin
   ```

2. Chạy `python run.py`, truy cập `http://127.0.0.1:5000/login`.
3. Quản trị viên tạo tài khoản giáo viên trong mục **Tài khoản**.
4. Người dùng có thể đổi mật khẩu tại menu tài khoản.

Mật khẩu được lưu dưới dạng hash Werkzeug. Form POST được bảo vệ CSRF. Vai trò hiện hỗ trợ: `ADMIN`, `GIAO_VIEN`.

## 6. Kiểm thử

```powershell
python -m unittest discover -s tests -v
```

## 7. Quy tắc làm việc với code

- Thêm route mới vào controller đúng phân hệ và đăng ký Blueprint tại `app/controllers/__init__.py`.
- Logic nghiệp vụ mới đặt trong Service; truy vấn dùng chung đặt trong DAO.
- Model chỉ mô tả cấu trúc và quan hệ dữ liệu, không xử lý request.
- Mỗi thay đổi cấu trúc bảng phải đi kèm migration.
- Không commit `.env`, file SQLite thực tế (`*.db`) hoặc thông tin đăng nhập.
- Giữ tên endpoint hiện có khi refactor để tránh làm hỏng liên kết trong template.

