from flask import Blueprint,flash,redirect,render_template,request,url_for
from app.dao.student_dao import StudentDAO
from app.dao.class_dao import ClassDAO
from app.services.class_service import ClassService
placements_bp=Blueprint('placements',__name__,url_prefix='/placements')
@placements_bp.route('/move',methods=['GET','POST'])
def move():
 if request.method=='POST':
  try:ClassService.move_student(int(request.form['ma_hs']),int(request.form['ma_lop']));flash('Da chuyen lop, lich su phan lop duoc giu lai.','success')
  except (ValueError,KeyError,TypeError) as e:flash(str(e),'danger')
  return redirect(url_for('placements.move'))
 return render_template('placements/move.html',students=StudentDAO.list(),classes=ClassDAO.list_classes())
