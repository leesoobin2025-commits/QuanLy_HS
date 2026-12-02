# Database SQLite

Dự án sử dụng SQLite làm database mặc định.

## Vị trí file

Với cấu hình:

```env
DATABASE_URL=sqlite:///school.db
```

Flask-SQLAlchemy lưu file tại:

```text
instance/school.db
```

File này được tạo tự động khi ứng dụng kết nối và ghi dữ liệu. Không cần tạo database bằng SQL Server Management Studio, MySQL Workbench hoặc chạy lệnh `CREATE DATABASE`.

## Tạo/cập nhật cấu trúc bảng

Schema được định nghĩa trong `app/models/` và quản lý bằng Flask-Migrate/Alembic:

```powershell
flask --app run.py db migrate -m "describe schema change"
flask --app run.py db upgrade
```

Khi checkout code mới có migration đã tồn tại, chỉ cần:

```powershell
flask --app run.py db upgrade
```

Không tự sửa file `instance/school.db` để thay đổi cấu trúc bảng; hãy sửa Model và tạo migration.

## Dữ liệu nền

```powershell
flask --app run.py seed-person1
flask --app run.py create-admin
```

Hai lệnh trên lần lượt tạo dữ liệu khối/quy định mặc định và tài khoản quản trị đầu tiên.

## Mở database để xem dữ liệu

Có thể dùng DB Browser for SQLite hoặc extension SQLite trong VS Code. Mở file `instance/school.db`.

## Lưu ý Git

- Không commit `instance/school.db`, `*.db`, `*.sqlite` hoặc `*.sqlite3`.
- Không xóa thư mục `migrations/` khi database đã có dữ liệu.
- Khi cần reset database trong môi trường phát triển, sao lưu trước rồi mới xóa file SQLite; sau đó chạy `flask --app run.py db upgrade` và seed lại dữ liệu.
