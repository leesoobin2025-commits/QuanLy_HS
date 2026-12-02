from app.models.nguoi_dung import NguoiDung

class UserDAO:
    @staticmethod
    def by_username(username):
        return NguoiDung.query.filter_by(ten_dang_nhap=username.strip().lower()).first()
    @staticmethod
    def by_id(user_id):
        return NguoiDung.query.get(int(user_id))
    @staticmethod
    def list_all():
        return NguoiDung.query.order_by(NguoiDung.vai_tro, NguoiDung.ho_ten).all()
