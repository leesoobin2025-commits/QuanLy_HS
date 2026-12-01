from app.extensions import db


class NamHoc(db.Model):
    __tablename__ = "nam_hoc"

    ma_nam_hoc = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ten_nam_hoc = db.Column(db.String(20), unique=True, nullable=False)
    ngay_bat_dau = db.Column(db.Date, nullable=False)
    ngay_ket_thuc = db.Column(db.Date, nullable=False)

    lops = db.relationship("Lop", back_populates="nam_hoc", lazy="select")

    __table_args__ = (
        db.CheckConstraint("ngay_ket_thuc > ngay_bat_dau", name="ck_nam_hoc_dates"),
    )
