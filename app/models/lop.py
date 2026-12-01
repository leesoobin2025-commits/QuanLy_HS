from app.extensions import db

class KhoiLop(db.Model):
    __tablename__='khoi_lop'
    ma_khoi=db.Column(db.Integer,primary_key=True)
    ten_khoi=db.Column(db.String(10),unique=True,nullable=False)
    lops=db.relationship('Lop',back_populates='khoi_lop')

class Lop(db.Model):
    __tablename__='lop'
    ma_lop=db.Column(db.Integer,primary_key=True,autoincrement=True)
    ten_lop=db.Column(db.String(30),nullable=False)
    ma_khoi=db.Column(db.Integer,db.ForeignKey('khoi_lop.ma_khoi'),nullable=False)
    ma_nam_hoc=db.Column(db.Integer,db.ForeignKey('nam_hoc.ma_nam_hoc'),nullable=False)
    khoi_lop=db.relationship('KhoiLop',back_populates='lops')
    nam_hoc=db.relationship('NamHoc',back_populates='lops')
    phan_lops=db.relationship('PhanLop',back_populates='lop')
    @property
    def si_so(self): return sum(1 for p in self.phan_lops if p.den_ngay is None)
    __table_args__=(db.UniqueConstraint('ten_lop','ma_nam_hoc',name='uq_lop_ten_nam_hoc'),)

class PhanLop(db.Model):
    __tablename__='phan_lop'
    ma_phan_lop=db.Column(db.Integer,primary_key=True,autoincrement=True)
    ma_hs=db.Column(db.Integer,db.ForeignKey('hoc_sinh.ma_hs'),nullable=False)
    ma_lop=db.Column(db.Integer,db.ForeignKey('lop.ma_lop'),nullable=False)
    ma_nam_hoc=db.Column(db.Integer,db.ForeignKey('nam_hoc.ma_nam_hoc'),nullable=False)
    tu_ngay=db.Column(db.Date,nullable=False)
    den_ngay=db.Column(db.Date)
    hoc_sinh=db.relationship('HocSinh',back_populates='phan_lops')
    lop=db.relationship('Lop',back_populates='phan_lops')
    nam_hoc=db.relationship('NamHoc')
    __table_args__=(db.CheckConstraint('den_ngay IS NULL OR den_ngay >= tu_ngay',name='ck_phan_lop_dates'),db.UniqueConstraint('ma_hs','ma_nam_hoc','tu_ngay',name='uq_phan_lop_student_year_start'))
    def ket_thuc_phan_lop(self,ngay):
        if ngay<self.tu_ngay: raise ValueError('Ngay ket thuc khong the truoc ngay bat dau.')
        self.den_ngay=ngay
