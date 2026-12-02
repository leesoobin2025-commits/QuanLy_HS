"""HTTP routes cho use case phân lớp học sinh (UC04)."""

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.dao.class_dao import ClassDAO
from app.services.allocation_service import AllocationService

allocation_bp = Blueprint("allocation", __name__, url_prefix="/allocation")


@allocation_bp.route("/", methods=["GET", "POST"])
def index():
    school_year_id = request.values.get("ma_nam_hoc", type=int)
    years = ClassDAO.list_years()
    classes = []
    unassigned_students = []
    preview_rows = []

    if school_year_id:
        result = AllocationService.preview(school_year_id)
        classes = result["classes"]
        unassigned_students = result["students"]
        preview_rows = result["preview"]

        if request.method == "POST" and request.form.get("confirm") == "yes":
            try:
                allocated_count = AllocationService.confirm(
                    school_year_id,
                    preview_rows,
                )
                flash(
                    f"Đã phân lớp {allocated_count} học sinh.",
                    "success",
                )
                return redirect(
                    url_for(
                        "allocation.index",
                        ma_nam_hoc=school_year_id,
                    )
                )
            except Exception:
                flash("Không thể lưu kết quả phân lớp.", "danger")

    return render_template(
        "allocation/index.html",
        years=years,
        classes=classes,
        unassigned=unassigned_students,
        preview=preview_rows,
        selected_year=school_year_id,
    )
