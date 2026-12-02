import click
from flask.cli import with_appcontext
from werkzeug.security import generate_password_hash
from app.extensions import db
from app.models.nguoi_dung import NguoiDung

def register_auth_commands(app):
    @app.cli.command('create-admin')
    @with_appcontext
    def create_admin():
        """Tạo tài khoản quản trị viên đầu tiên bằng lời nhắc an toàn."""
        if NguoiDung.query.filter_by(vai_tro='ADMIN').first():
            click.echo('He thong da co quan tri vien. Hay dang nhap va tao tai khoan trong muc Tai khoan.')
            return
        username=click.prompt('Ten dang nhap')
        full_name=click.prompt('Ho va ten')
        password=click.prompt('Mat khau (toi thieu 8 ky tu)',hide_input=True,confirmation_prompt=True)
        username=username.strip().lower()
        if len(username)<4 or len(password)<8:
            raise click.ClickException('Ten dang nhap can it nhat 4 ky tu va mat khau can it nhat 8 ky tu.')
        if NguoiDung.query.filter_by(ten_dang_nhap=username).first():
            raise click.ClickException('Ten dang nhap da ton tai.')
        db.session.add(NguoiDung(ten_dang_nhap=username,ho_ten=full_name.strip(),mat_khau_hash=generate_password_hash(password),vai_tro='ADMIN'))
        db.session.commit()
        click.echo('Da tao tai khoan ADMIN. Hay dang nhap tai /login.')
