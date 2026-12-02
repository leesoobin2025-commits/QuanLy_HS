"""Truy vấn dữ liệu phục vụ use case phân lớp học sinh."""

from sqlalchemy import select

from app.extensions import db
from app.models.hoc_sinh import HocSinh
from app.models.lop import PhanLop


class AllocationDAO:
    """Các truy vấn dữ liệu đầu vào cho việc phân lớp."""

    @staticmethod
    def list_unassigned_students(school_year_id):
        """Lấy học sinh đang chờ phân lớp và chưa có phân lớp hiệu lực."""
        active_student_ids = (
            select(PhanLop.ma_hs)
            .where(
                PhanLop.ma_nam_hoc == school_year_id,
                PhanLop.den_ngay.is_(None),
            )
        )

        return (
            HocSinh.query
            .filter(
                HocSinh.trang_thai == "CHO_PHAN_LOP",
                ~HocSinh.ma_hs.in_(active_student_ids),
            )
            .order_by(HocSinh.ho_ten)
            .all()
        )
