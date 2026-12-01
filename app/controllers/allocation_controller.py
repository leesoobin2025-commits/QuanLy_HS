from datetime import date
from flask import Blueprint,flash,redirect,render_template,request,url_for
from app.extensions import db
from app.models.hoc_sinh import HocSinh
from app.models.lop import PhanLop
from app.models.quy_dinh import QuyDinh
from app.dao.class_dao import ClassDAO
allocation_bp=Blueprint('allocation',__name__,url_prefix='/allocation')
@allocation_bp.route('/',methods=['GET','POST'])
def index():
 years=ClassDAO.list_years();year_id=request.values.get('ma_nam_hoc',type=int);classes=ClassDAO.list_classes(year_id);unassigned=[];preview=[]
 if year_id:
  assigned=db.session.query(PhanLop.ma_hs).filter_by(ma_nam_hoc=year_id,den_ngay=None).subquery()
  unassigned=HocSinh.query.filter(HocSinh.trang_thai=='CHO_PHAN_LOP',~HocSinh.ma_hs.in_(assigned)).order_by(HocSinh.ho_ten).all()
  if request.method=='POST':
   r=QuyDinh.query.filter_by(ten_quy_dinh='si_so_toi_da').first();limit=int(r.gia_tri) if r else 40;counts={c.ma_lop:c.si_so for c in classes}
   for s in sorted(unassigned,key=lambda x:(x.ho_ten.split()[-1].casefold(),x.ho_ten.casefold())):
    eligible=[c for c in classes if counts[c.ma_lop]<limit]
    if not eligible:break
    c=min(eligible,key=lambda x:(counts[x.ma_lop],x.ten_lop));preview.append((s,c));counts[c.ma_lop]+=1
   if request.form.get('confirm')=='yes':
    try:
     for s,c in preview:db.session.add(PhanLop(ma_hs=s.ma_hs,ma_lop=c.ma_lop,ma_nam_hoc=year_id,tu_ngay=max(date.today(),c.nam_hoc.ngay_bat_dau)));s.trang_thai='DANG_HOC'
     db.session.commit();flash('Da phan lop %d hoc sinh.'%len(preview),'success');return redirect(url_for('allocation.index',ma_nam_hoc=year_id))
    except Exception:db.session.rollback();flash('Khong the luu ket qua phan lop.','danger')
 return render_template('allocation/index.html',years=years,classes=classes,unassigned=unassigned,preview=preview,selected_year=year_id)
