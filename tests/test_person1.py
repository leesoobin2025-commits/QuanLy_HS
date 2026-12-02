import unittest
from app import create_app
from app.extensions import db
from app.services.student_service import StudentService
from app.models.hoc_sinh import HocSinh

class PersonOneTests(unittest.TestCase):
 def setUp(self):
  self.app=create_app({'TESTING':True,'WTF_CSRF_ENABLED':False,'SQLALCHEMY_DATABASE_URI':'sqlite://'})
  self.ctx=self.app.app_context();self.ctx.push();db.create_all()
 def tearDown(self):
  db.session.remove();db.drop_all();self.ctx.pop()
 def test_receive_valid_student(self):
  s=StudentService.receive({'ho_ten':'Nguyen Van A','gioi_tinh':'NAM','ngay_sinh':'2008-01-01','ngay_tiep_nhan':'2026-09-01','dia_chi':'TP HCM'})
  self.assertEqual(s.trang_thai,'CHO_PHAN_LOP')
  self.assertEqual(s.thong_tin_tiep_nhan.loai_tiep_nhan,1)
 def test_reject_age_outside_policy(self):
  with self.assertRaises(ValueError):StudentService.receive({'ho_ten':'A','gioi_tinh':'NAM','ngay_sinh':'2015-01-01','ngay_tiep_nhan':'2026-09-01','dia_chi':'TP HCM'})
 def test_student_model_table_is_registered(self):
  self.assertIn('hoc_sinh',db.metadata.tables)
if __name__=='__main__':unittest.main()
