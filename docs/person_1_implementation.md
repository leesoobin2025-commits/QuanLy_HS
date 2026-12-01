# Người 1 – Database & học sinh

## Phạm vi đã đưa lên nhánh feature/person-1-database-students

- Entity HocSinh, ThongTinTiepNhan, NamHoc, KhoiLop, Lop, PhanLop, QuyDinh.
- Quan hệ ORM giữa học sinh, thông tin tiếp nhận, lớp và năm học.
- Sĩ số là thuộc tính dẫn xuất từ các phân lớp đang hiệu lực, không lưu trùng trong bảng lớp.
- DAO và Service cho hồ sơ học sinh, lớp học, chuyển lớp.
- Routes/templates cho tiếp nhận, tra cứu, xem hồ sơ; quản lý lớp; lập danh sách lớp có bước xem trước/xác nhận; chuyển lớp; quản lý quy định và năm học.
- Khung giao diện dùng chung base.html, sidebar, CSS.

## Khởi tạo MySQL

1. Chạy database/create_database.sql bằng MySQL Workbench hoặc mysql CLI.
2. Tạo .env từ .env.example và đặt DATABASE_URL theo dạng:
   mysql+pymysql://USER:PASSWORD@127.0.0.1:3306/quan_ly_hoc_sinh?charset=utf8mb4
3. Cài dependencies: python -m pip install -r requirements.txt
4. Tạo migration: flask --app run.py db migrate -m "initial schema"
5. Áp dụng: flask --app run.py db upgrade
6. Tạo khối 10, 11, 12 và quy định mặc định: flask --app run.py seed-person1

Không commit .env hoặc thông tin đăng nhập thật. SQLite vẫn là cấu hình mặc định để chạy nhanh trong môi trường phát triển.

## Quy tắc nghiệp vụ được áp dụng

- Tuổi tiếp nhận từ 15 đến 20 tại ngày tiếp nhận (BR-01).
- Sĩ số tối đa mặc định 40, đọc từ QuyDinh (BR-03).
- Một học sinh chỉ có một phân lớp đang hiệu lực trong một năm học; lịch sử phân lớp được giữ (BR-02/UC05).
- UC04 sắp học sinh theo tên gọi rồi phân bổ lần lượt vào lớp đang ít học sinh nhất, không vượt giới hạn sĩ số.
- Học sinh chuyển trường lưu trường cũ và thông tin tiếp nhận riêng; không trộn điểm trường cũ vào bảng điểm chính thức.
