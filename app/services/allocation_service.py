"""Nghiệp vụ lập danh sách và xác nhận phân lớp (UC04)."""

from datetime import date

from app.dao.allocation_dao import AllocationDAO
from app.dao.class_dao import ClassDAO
from app.extensions import db
from app.models.lop import PhanLop
from app.models.quy_dinh import QuyDinh


class AllocationService:
    """Điều phối thuật toán phân lớp và lưu kết quả."""

    @staticmethod
    def _max_class_size():
        rule = QuyDinh.query.filter_by(
            ten_quy_dinh="si_so_toi_da"
        ).first()
        return int(rule.gia_tri) if rule else 40

    @classmethod
    def preview(cls, school_year_id):
        """Tạo danh sách phân lớp dự kiến, chưa ghi thay đổi vào database."""
        classes = ClassDAO.list_classes(year_id=school_year_id)
        students = AllocationDAO.list_unassigned_students(school_year_id)

        counts = {classroom.ma_lop: classroom.si_so for classroom in classes}
        max_size = cls._max_class_size()
        preview_rows = []

        def student_sort_key(student):
            name_parts = student.ho_ten.strip().split()
            last_name = name_parts[-1].casefold() if name_parts else ""
            return last_name, student.ho_ten.casefold()

        for student in sorted(students, key=student_sort_key):
            eligible_classes = [
                classroom
                for classroom in classes
                if counts[classroom.ma_lop] < max_size
            ]

            if not eligible_classes:
                break

            target_class = min(
                eligible_classes,
                key=lambda classroom: (
                    counts[classroom.ma_lop],
                    classroom.ten_lop,
                ),
            )
            preview_rows.append((student, target_class))
            counts[target_class.ma_lop] += 1

        return {
            "classes": classes,
            "students": students,
            "preview": preview_rows,
        }

    @classmethod
    def confirm(cls, school_year_id, preview_rows, on_date=None):
        """Lưu kết quả preview trong một transaction."""
        allocation_date = on_date or date.today()

        try:
            for student, classroom in preview_rows:
                db.session.add(
                    PhanLop(
                        ma_hs=student.ma_hs,
                        ma_lop=classroom.ma_lop,
                        ma_nam_hoc=school_year_id,
                        tu_ngay=max(
                            allocation_date,
                            classroom.nam_hoc.ngay_bat_dau,
                        ),
                    )
                )
                student.trang_thai = "DANG_HOC"

            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

        return len(preview_rows)
