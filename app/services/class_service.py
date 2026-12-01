from datetime import date
from app.extensions import db
from app.models.hoc_sinh import HocSinh
from app.models.lop import Lop, KhoiLop, PhanLop
from app.models.nam_hoc import NamHoc
from app.models.quy_dinh import QuyDinh

class ClassService:
    @staticmethod
    def max_size():
        r=QuyDinh.query.filter_by(ten_quy_dinh='si_so_toi_da').first()
        return int(r.gia_tri) if r else 40
    @classmethod
    def create_class(cls,name,grade_id,year_id):
        year=db.session.get(NamHoc,year_id)
        if not name or not name.strip(): raise ValueError('Ten lop khong duoc de trong.')
        if not db.session.get(KhoiLop,grade_id) or not year: raise ValueError('Khoi lop hoac nam hoc khong ton tai.')
        if year.ngay_ket_thuc < date.today(): raise ValueError('Khong the tao lop cho nam hoc da ket thuc.')
        if Lop.query.filter_by(ten_lop=name.strip(),ma_nam_hoc=year_id).first(): raise ValueError('Ten lop da ton tai trong nam hoc.')
        obj=Lop(ten_lop=name.strip(),ma_khoi=grade_id,ma_nam_hoc=year_id); db.session.add(obj); db.session.commit(); return obj
    @classmethod
    def move_student(cls,student_id,target_id,on_date=None):
        on_date=on_date or date.today(); student=db.session.get(HocSinh,student_id); target=db.session.get(Lop,target_id)
        if not student or not target: raise ValueError('Hoc sinh hoac lop khong ton tai.')
        active=PhanLop.query.filter_by(ma_hs=student_id,ma_nam_hoc=target.ma_nam_hoc,den_ngay=None).first()
        if active and active.ma_lop==target_id: raise ValueError('Hoc sinh da thuoc lop nay.')
        if active and active.lop.ma_khoi != target.ma_khoi: raise ValueError('UC05 chi ho tro chuyen lop trong cung khoi va nam hoc.')
        if target.nam_hoc.ngay_ket_thuc < on_date: raise ValueError('Khong the chuyen lop trong nam hoc da ket thuc.')
        if target.si_so >= cls.max_size(): raise ValueError('Lop da dat si so toi da theo BR-03.')
        if active: active.den_ngay=on_date
        db.session.add(PhanLop(ma_hs=student_id,ma_lop=target_id,ma_nam_hoc=target.ma_nam_hoc,tu_ngay=on_date)); student.trang_thai='DANG_HOC'
        try: db.session.commit()
        except Exception: db.session.rollback(); raise
        return student
