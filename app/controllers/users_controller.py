from flask import Blueprint,flash,redirect,render_template,request,url_for
from flask_login import current_user,login_required
from app.dao.user_dao import UserDAO
from app.extensions import db
users_bp=Blueprint('users',__name__,url_prefix='/users')

@users_bp.get('/')
@login_required
def index():
    if current_user.vai_tro!='ADMIN': flash('Bạn không có quyền truy cập.','danger');return redirect(url_for('main.home'))
    return render_template('users/index.html',users=UserDAO.list_all())

@users_bp.post('/<int:user_id>/role')
@login_required
def update_role(user_id):
    if current_user.vai_tro!='ADMIN': flash('Bạn không có quyền thực hiện thao tác này.','danger');return redirect(url_for('main.home'))
    user=UserDAO.by_id(user_id);role=request.form.get('vai_tro')
    if not user or role not in ('ADMIN','GIAO_VIEN'): flash('Tài khoản hoặc vai trò không hợp lệ.','danger')
    elif user.ma_nd==current_user.ma_nd and role!='ADMIN': flash('Không thể tự hạ quyền quản trị của chính mình.','danger')
    else: user.vai_tro=role;db.session.commit();flash('Đã cập nhật vai trò.','success')
    return redirect(url_for('users.index'))
