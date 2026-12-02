from werkzeug.security import check_password_hash, generate_password_hash
from app.extensions import db
from app.models.nguoi_dung import NguoiDung
from app.dao.user_dao import UserDAO

class AuthService:
    @staticmethod
    def authenticate(username, password):
        user = UserDAO.by_username((username or '').strip())
        if user and user.is_active and check_password_hash(user.mat_khau_hash, password or ''):
            return user
        return None
    @staticmethod
    def create_user(username, full_name, password, role='GIAO_VIEN'):
        username=(username or '').strip().lower(); full_name=(full_name or '').strip(); password=password or ''
        if len(username)<4 or len(username)>50 or not username.replace('_','').replace('.','').isalnum():
            raise ValueError('Tên đăng nhập phải từ 4–50 ký tự, chỉ gồm chữ, số, dấu chấm hoặc gạch dưới.')
        if not full_name or len(full_name)>100: raise ValueError('Vui lòng nhập họ tên hợp lệ.')
        if len(password)<8: raise ValueError('Mật khẩu phải có ít nhất 8 ký tự.')
        if UserDAO.by_username(username): raise ValueError('Tên đăng nhập đã tồn tại.')
        if role not in ('ADMIN','GIAO_VIEN'): raise ValueError('Vai trò không hợp lệ.')
        user=NguoiDung(ten_dang_nhap=username,ho_ten=full_name,mat_khau_hash=generate_password_hash(password),vai_tro=role)
        db.session.add(user); db.session.commit(); return user
    @staticmethod
    def change_password(user, current_password, new_password, confirm_password):
        if not check_password_hash(user.mat_khau_hash,current_password or ''): raise ValueError('Mật khẩu hiện tại không chính xác.')
        if len(new_password or '')<8: raise ValueError('Mật khẩu mới phải có ít nhất 8 ký tự.')
        if new_password!=confirm_password: raise ValueError('Mật khẩu xác nhận không khớp.')
        user.mat_khau_hash=generate_password_hash(new_password);db.session.commit()
