# Người 1 – Database và quản lý học sinh

## Phạm vi triển khai

- Entity `HocSinh`, `ThongTinTiepNhan`, `NamHoc`, `KhoiLop`, `Lop`, `PhanLop`, `QuyDinh`.
- Quan hệ ORM giữa học sinh, thông tin tiếp nhận, lớp và năm học.
- Sĩ số là thuộc tính dẫn xuất từ các phân lớp đang hiệu lực, không lưu trùng trong bảng lớp.
- DAO/Service cho truy vấn học sinh, lớp học và nghiệp vụ chuyển lớp.
- Routes/templates cho tiếp nhận, tra cứu, xem hồ sơ; quản lý lớp; lập danh sách lớp có bước xem trước/xác nhận; chuyển lớp; quản lý quy định và năm học.
- UC04 được tách thuật toán và transaction vào `app/services/allocation_service.py`; truy vấn học sinh chờ phân lớp nằm trong `app/dao/allocation_dao.py`.

## Database SQLite

Ứng dụng sử dụng SQLite mặc định:

```env
DATABASE_URL=sqlite:///school.db
```

File thực tế được lưu tại `instance/school.db`. SQLite tự tạo file khi ứng dụng kết nối; không cần chạy lệnh `CREATE DATABASE`, không cần MySQL Workbench và không cần PyMySQL.

Tạo/cập nhật schema thông qua Flask-Migrate:

```powershell
flask --app run.py db migrate -m "describe schema change"
flask --app run.py db upgrade
```

Tạo dữ liệu nền:

```powershell
flask --app run.py seed-person1
flask --app run.py create-admin
```

Hướng dẫn đầy đủ: `database/README.md`.

## Quy tắc nghiệp vụ được áp dụng

- Tuổi tiếp nhận từ 15 đến 20 tại ngày tiếp nhận (BR-01).
- Sĩ số tối đa mặc định 40, đọc từ `QuyDinh` (BR-03).
- Một học sinh chỉ có một phân lớp đang hiệu lực trong một năm học; lịch sử phân lớp được giữ (BR-02/UC05).
- UC04 sắp học sinh theo tên gọi rồi phân bổ lần lượt vào lớp đang ít học sinh nhất, không vượt giới hạn sĩ số.
- Học sinh chuyển trường lưu trường cũ và thông tin tiếp nhận riêng; không trộn điểm trường cũ vào bảng điểm chính thức.
