from app.models.lop import Lop, KhoiLop
from app.models.nam_hoc import NamHoc

class ClassDAO:
    @staticmethod
    def list_classes(year_id=None, grade_id=None):
        q=Lop.query
        if year_id: q=q.filter_by(ma_nam_hoc=year_id)
        if grade_id: q=q.filter_by(ma_khoi=grade_id)
        return q.order_by(Lop.ma_khoi,Lop.ten_lop).all()
    @staticmethod
    def list_grades(): return KhoiLop.query.order_by(KhoiLop.ma_khoi).all()
    @staticmethod
    def list_years(): return NamHoc.query.order_by(NamHoc.ngay_bat_dau.desc()).all()
