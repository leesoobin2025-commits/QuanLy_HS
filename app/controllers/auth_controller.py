from flask import Blueprint,flash,redirect,render_template,request,url_for
from flask_login import current_user,login_required,login_user,logout_user
from app.services.auth_service import AuthService

auth_bp=Blueprint('auth',__name__)

@auth_bp.route('/login',methods=['GET','POST'])
def login():
    if current_user.is_authenticated: return redirect(url_for('main.home'))
    if request.method=='POST':
        user=AuthService.authenticate(request.form.get('ten_dang_nhap'),request.form.get('mat_khau'))
        if user:
            login_user(user,remember=request.form.get('remember')=='1')
            next_url=request.args.get('next')
            if next_url and next_url.startswith('/') and not next_url.startswith('//'): return redirect(next_url)
            return redirect(url_for('main.home'))
        flash('Tên đăng nhập hoặc mật khẩu không đúng.','danger')
    return render_template('auth/login.html')

@auth_bp.route('/register',methods=['GET','POST'])
@login_required
def register():
    if current_user.vai_tro!='ADMIN':
        flash('Chỉ quản trị viên mới được tạo tài khoản.','danger');return redirect(url_for('main.home'))
    if request.method=='POST':
        try:
            AuthService.create_user(request.form.get('ten_dang_nhap'),request.form.get('ho_ten'),request.form.get('mat_khau'),'GIAO_VIEN')
            flash('Đã tạo tài khoản giáo viên.','success');return redirect(url_for('users.index'))
        except ValueError as e: flash(str(e),'danger')
    return render_template('auth/register.html')

@auth_bp.route('/logout',methods=['POST'])
@login_required
def logout():
    logout_user();flash('Bạn đã đăng xuất.','success');return redirect(url_for('auth.login'))

@auth_bp.route('/change-password',methods=['GET','POST'])
@login_required
def change_password():
    if request.method=='POST':
        try:
            AuthService.change_password(current_user,request.form.get('mat_khau_hien_tai'),request.form.get('mat_khau_moi'),request.form.get('xac_nhan_mat_khau'))
            flash('Đổi mật khẩu thành công.','success');return redirect(url_for('main.home'))
        except ValueError as e: flash(str(e),'danger')
    return render_template('auth/change_password.html')
