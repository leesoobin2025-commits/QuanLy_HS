from datetime import date
from flask import Blueprint,flash,redirect,render_template,request,url_for
from app.extensions import db
from app.models.nam_hoc import NamHoc
from app.models.quy_dinh import QuyDinh
academics_bp=Blueprint('academics',__name__)
@academics_bp.get('/rules')
def rules():return render_template('academics/rules.html',rules=QuyDinh.query.order_by(QuyDinh.ten_quy_dinh).all())
@academics_bp.post('/rules')
def update_rule():
 k=request.form.get('ten_quy_dinh','').strip();v=request.form.get('gia_tri','').strip()
 if not k or not v:flash('Ten va gia tri khong duoc de trong.','danger')
 else:
  o=db.session.get(QuyDinh,k)
  if o:o.gia_tri=v
  else:db.session.add(QuyDinh(ten_quy_dinh=k,gia_tri=v))
  db.session.commit();flash('Da cap nhat quy dinh.','success')
 return redirect(url_for('academics.rules'))
@academics_bp.route('/school-years',methods=['GET','POST'])
def school_years():
 if request.method=='POST':
  try:
   a=date.fromisoformat(request.form['ngay_bat_dau']);b=date.fromisoformat(request.form['ngay_ket_thuc'])
   if b<=a:raise ValueError('Ngay ket thuc phai sau ngay bat dau.')
   db.session.add(NamHoc(ten_nam_hoc=request.form['ten_nam_hoc'].strip(),ngay_bat_dau=a,ngay_ket_thuc=b));db.session.commit();flash('Da tao nam hoc.','success')
  except Exception as e:db.session.rollback();flash(str(e),'danger')
 return render_template('academics/school_years.html',years=NamHoc.query.order_by(NamHoc.ngay_bat_dau.desc()).all())
