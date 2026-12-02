from flask import Blueprint,flash,redirect,render_template,request,url_for
from app.dao.class_dao import ClassDAO
from app.services.class_service import ClassService
classes_bp=Blueprint('classes',__name__,url_prefix='/classes')
@classes_bp.get('/')
def index():return render_template('classes/index.html',classes=ClassDAO.list_classes(request.args.get('ma_nam_hoc',type=int),request.args.get('ma_khoi',type=int)),years=ClassDAO.list_years(),grades=ClassDAO.list_grades())
@classes_bp.post('/new')
def create():
 try:ClassService.create_class(request.form.get('ten_lop'),int(request.form['ma_khoi']),int(request.form['ma_nam_hoc']));flash('Da tao lop hoc.','success')
 except (ValueError,KeyError,TypeError) as e:flash(str(e),'danger')
 return redirect(url_for('classes.index'))
