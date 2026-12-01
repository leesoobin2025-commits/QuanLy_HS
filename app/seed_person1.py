"""Du lieu nen cho phan Nguoi 1; chay: flask --app run.py seed-person1."""
import click
from flask.cli import with_appcontext
from app.extensions import db
from app.models.lop import KhoiLop
from app.models.quy_dinh import QuyDinh

def register_seed_command(app):
    @app.cli.command('seed-person1')
    @with_appcontext
    def seed_person1():
        for code in (10, 11, 12):
            if not db.session.get(KhoiLop, code):
                db.session.add(KhoiLop(ma_khoi=code, ten_khoi=str(code)))
        for key, value in [('tuoi_tiep_nhan_toi_thieu','15'),('tuoi_tiep_nhan_toi_da','20'),('si_so_toi_da','40')]:
            if not db.session.get(QuyDinh, key): db.session.add(QuyDinh(ten_quy_dinh=key, gia_tri=value))
        db.session.commit()
        click.echo('Da tao khoi 10-12 va quy dinh mac dinh.')
