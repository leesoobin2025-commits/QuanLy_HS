# Kiến trúc mã nguồn

## Mục tiêu

Tổ chức mã nguồn theo nghiệp vụ và phân tách trách nhiệm. Cấu trúc tham khảo từ repository HuyPhan2904/QuanLy_HS, nhưng triển khai theo hướng dễ bảo trì hơn và phù hợp database SQLite.

## Trách nhiệm từng lớp

### Controllers – `app/controllers/`

- Khai báo Flask Blueprint và URL.
- Nhận dữ liệu từ query string, form hoặc path.
- Gọi Service để thực hiện nghiệp vụ.
- Chọn template/redirect và hiển thị thông báo.
- Không tự viết truy vấn ORM phức tạp, không tự điều phối transaction.

### Services – `app/services/`

- Chứa quy tắc nghiệp vụ (BR), kiểm tra tính hợp lệ và thuật toán.
- Điều phối nhiều DAO khi một use case cần nhiều nguồn dữ liệu.
- Xác định ranh giới transaction và rollback khi có lỗi.
- Trả kết quả cho Controller; không phụ thuộc vào Flask request hoặc template.

### DAO – `app/dao/`

- Đóng gói truy vấn SQLAlchemy theo thực thể hoặc nhóm dữ liệu.
- Cung cấp hàm lấy danh sách, tìm theo ID, lọc và lưu/truy xuất dữ liệu.
- Không chứa quy tắc nghiệp vụ như giới hạn sĩ số, độ tuổi hoặc điều kiện chuyển lớp.

### Models – `app/models/`

- Khai báo bảng, cột, kiểu dữ liệu, khóa chính/ngoại và relationship.
- Tính toán thuộc tính dẫn xuất đơn giản nếu phù hợp.
- Không xử lý HTTP request, flash message hoặc điều hướng.

### Templates và Static

- `app/templates/<feature>/`: giao diện theo phân hệ (students, classes, allocation, placements, academics, auth, users).
- `app/templates/base.html`: layout chung.
- `app/static/css/`, `js/`, `images/`: tài nguyên giao diện.

### Các thư mục cấp dự án

- `migrations/`: lịch sử thay đổi schema.
- `database/`: hướng dẫn cấu hình, backup và thao tác SQLite; không chứa file database runtime.
- `docs/`: đặc tả nghiệp vụ, kiến trúc và hướng dẫn kỹ thuật.
- `tests/`: kiểm thử độc lập theo lớp và use case.

## Luồng phụ thuộc

```text
Controller -> Service -> DAO -> Model -> SQLite
     |           |
     |           +-- validation / business rules / transaction
     +-- HTTP / template / redirect
```

Model được DAO sử dụng; Service gọi DAO. Tránh import Controller trong Service/DAO để không tạo vòng phụ thuộc.

## Quy tắc khi bổ sung nghiệp vụ

1. Xác định phân hệ/use case.
2. Thêm hoặc điều chỉnh Model nếu schema thay đổi.
3. Tạo migration nếu có thay đổi schema.
4. Bổ sung DAO cho truy vấn dữ liệu cần tái sử dụng.
5. Bổ sung Service cho quy tắc nghiệp vụ.
6. Controller chỉ kết nối request với Service.
7. Template đặt trong thư mục phân hệ tương ứng.
8. Bổ sung test cho Service và route quan trọng.

Không tạo file chỉ để đủ số lượng. Chỉ tách file khi có một trách nhiệm độc lập, có khả năng tái sử dụng hoặc cần kiểm thử riêng.
