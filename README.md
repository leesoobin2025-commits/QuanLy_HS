# Hệ thống quản lý học sinh – Flask (kiến trúc xây dựng mới)

Project mới được xây dựng lại từ đầu về mặt kiến trúc, nhưng giữ phạm vi nghiệp vụ và quy tắc trong project gốc. Không sao chép `legacy_app.py` hoặc adapter cũ vào kiến trúc đích.

## Phạm vi nghiệp vụ

- Toàn bộ UC01–UC17 vẫn thuộc phạm vi.
- Triển khai sâu: UC04 (lập danh sách lớp), UC06 (bảng điểm), UC08 (báo cáo tổng kết môn học), UC10 (quản lý/áp dụng môn học).
- Các UC còn lại triển khai ở mức cơ bản, đúng luồng hoạt động được mô tả trong source.
- Baseline nghiệp vụ và các điểm còn chờ xác nhận: `docs/business_scope.md`.

## Trạng thái hiện tại

**Giai đoạn 1 – Foundation & Application Factory.** Đây là bộ khung Flask sạch. Nghiệp vụ, SQLAlchemy Models và schema sẽ được triển khai ở các giai đoạn tiếp theo.

## Công nghệ

- Python 3.10+
- Flask 3.x
- Flask-SQLAlchemy
- Flask-Migrate / Alembic
- Flask-Login
- Flask-WTF (CSRF protection)
- SQLite
- openpyxl (dùng ở chức năng xuất Excel)

## Cài đặt trên Windows

```powershell
python -c "import sys; print(sys.executable)"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python run.py
```

Truy cập `http://127.0.0.1:5000` và `http://127.0.0.1:5000/health`.

Chọn đúng interpreter `.venv\Scripts\python.exe` trong VS Code. Không dùng `pip` của một Python rồi chạy bằng một Python khác.

## Kiểm thử

```powershell
python -m unittest discover -s tests -v
```

## Lộ trình

1. Foundation & Application Factory – đang hoàn thiện.
2. SQLAlchemy Models, quan hệ và migration.
3. DAO – truy vấn dữ liệu.
4. Authentication và phân quyền.
5. Services – nghiệp vụ.
6. Controllers – kết nối route với service.
7. Giao diện – tái sử dụng và kết nối template có sẵn.
8. Reports và Excel.
9. Tích hợp, kiểm thử UC04/UC06/UC08/UC10 và đóng gói cuối cùng.

## Database MySQL và phần Người 1

Cấu hình mặc định vẫn dùng SQLite để chạy nhanh. Để dùng MySQL 8:

1. Chạy script `database/create_database.sql` trong MySQL Workbench.
2. Sao chép `.env.example` thành `.env`, đặt `DATABASE_URL=mysql+pymysql://USER:PASSWORD@127.0.0.1:3306/quan_ly_hoc_sinh?charset=utf8mb4`.
3. Cài thư viện bằng `python -m pip install -r requirements.txt`.
4. Sinh migration: `flask --app run.py db migrate -m "initial schema"`.
5. Áp dụng migration: `flask --app run.py db upgrade`.
6. Tạo khối 10–12 và quy định mặc định: `flask --app run.py seed-person1`.

Không commit file `.env` hoặc mật khẩu database. Chi tiết phạm vi Người 1 nằm trong `docs/person_1_implementation.md`.

## Đăng nhập và quản lý tài khoản

Ứng dụng yêu cầu đăng nhập trước khi truy cập các chức năng nghiệp vụ. Không mở đăng ký công khai để tránh người lạ tự tạo tài khoản quản trị/giáo viên.

1. Sau khi tạo database và chạy migration (`flask --app run.py db upgrade`), tạo quản trị viên đầu tiên bằng `flask --app run.py create-admin`.
2. Chạy ứng dụng `python run.py`, mở `http://127.0.0.1:5000/login` và đăng nhập bằng tài khoản vừa tạo.
3. Quản trị viên vào mục **Tài khoản** → **Tạo tài khoản giáo viên** để cấp tài khoản cho giáo viên.
4. Người dùng có thể đổi mật khẩu tại menu tài khoản góc phải.

Mật khẩu được lưu dưới dạng hash Werkzeug, không lưu mật khẩu gốc. Form POST được bảo vệ CSRF. Vai trò hỗ trợ: `ADMIN`, `GIAO_VIEN`.
