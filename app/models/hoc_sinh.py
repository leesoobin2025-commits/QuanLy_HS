"""Entity HocSinh theo Class Diagram."""
from app.extensions import db


class HocSinh(db.Model):
    __tablename__ = "hoc_sinh"

    ma_hs = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ho_ten = db.Column(db.String(100), nullable=False, index=True)
    gioi_tinh = db.Column(db.String(10), nullable=False)
    ngay_sinh = db.Column(db.Date, nullable=False, index=True)
    dia_chi = db.Column(db.String(255), nullable=False)
    so_dien_thoai = db.Column(db.String(15))
    email = db.Column(db.String(120))
    ngay_tiep_nhan = db.Column(db.Date, nullable=False)
    trang_thai = db.Column(db.String(20), nullable=False, default="CHO_PHAN_LOP", index=True)

    thong_tin_tiep_nhan = db.relationship(
        "ThongTinTiepNhan", back_populates="hoc_sinh",
        cascade="all, delete-orphan", uselist=False
    )
    phan_lops = db.relationship("PhanLop", back_populates="hoc_sinh", lazy="select")

    __table_args__ = (
        db.CheckConstraint("gioi_tinh IN ('NAM', 'NU', 'KHAC')", name="ck_hoc_sinh_gioi_tinh"),
        db.CheckConstraint(
            "trang_thai IN ('CHO_PHAN_LOP', 'DANG_HOC', 'DA_CHUYEN', 'DA_TOT_NGHIEP', 'DA_NGHI_HOC')",
            name="ck_hoc_sinh_trang_thai"
        ),
    )

    @property
    def lop_hien_tai(self):
        """Lop dang hoc duoc tinh tu phan lop con hieu luc."""
        active = [p for p in self.phan_lops if p.den_ngay is None]
        return active[-1].lop if active else None

    def __repr__(self):
        return f"<HocSinh {self.ma_hs}: {self.ho_ten}>"
