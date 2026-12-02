"""HTTP routes cho nghiệp vụ chuyển lớp (UC05)."""

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from app.dao.class_dao import ClassDAO
from app.dao.student_dao import StudentDAO
from app.services.class_service import ClassService

placements_bp = Blueprint(
    "placements",
    __name__,
    url_prefix="/placements",
)


@placements_bp.route("/move", methods=["GET", "POST"])
def move():
    if request.method == "POST":
        try:
            ClassService.move_student(
                student_id=int(request.form["ma_hs"]),
                target_id=int(request.form["ma_lop"]),
            )
            flash(
                "Đã chuyển lớp, lịch sử phân lớp được giữ lại.",
                "success",
            )
        except (ValueError, KeyError, TypeError) as error:
            flash(str(error), "danger")

        return redirect(url_for("placements.move"))

    return render_template(
        "placements/move.html",
        students=StudentDAO.list(),
        classes=ClassDAO.list_classes(),
    )
