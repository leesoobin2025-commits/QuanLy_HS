import unittest
from app import create_app
from app.extensions import db
from app.models.nguoi_dung import NguoiDung
from app.services.auth_service import AuthService

class AuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.app=create_app({'TESTING':True,'WTF_CSRF_ENABLED':False,'SECRET_KEY':'test-secret','SQLALCHEMY_DATABASE_URI':'sqlite://'})
        self.ctx=self.app.app_context();self.ctx.push();db.create_all()
        self.client=self.app.test_client()
    def tearDown(self):
        db.session.remove();db.drop_all();self.ctx.pop()
    def test_password_is_hashed(self):
        user=AuthService.create_user('teacher01','Teacher One','securepass123','GIAO_VIEN')
        self.assertNotEqual(user.mat_khau_hash,'securepass123')
        self.assertIsNotNone(AuthService.authenticate('teacher01','securepass123'))
        self.assertIsNone(AuthService.authenticate('teacher01','wrong-password'))
    def test_login_page_is_public_and_dashboard_is_protected(self):
        self.assertEqual(self.client.get('/login').status_code,200)
        response=self.client.get('/',follow_redirects=False)
        self.assertEqual(response.status_code,302)
        self.assertIn('/login',response.headers['Location'])
    def test_login_then_logout(self):
        AuthService.create_user('admin01','Admin User','securepass123','ADMIN')
        response=self.client.post('/login',data={'ten_dang_nhap':'admin01','mat_khau':'securepass123'},follow_redirects=False)
        self.assertEqual(response.status_code,302)
        response=self.client.post('/logout',follow_redirects=False)
        self.assertEqual(response.status_code,302)
    def test_teacher_cannot_open_register(self):
        AuthService.create_user('teacher01','Teacher One','securepass123','GIAO_VIEN')
        self.client.post('/login',data={'ten_dang_nhap':'teacher01','mat_khau':'securepass123'})
        response=self.client.get('/register',follow_redirects=False)
        self.assertEqual(response.status_code,302)
    def test_duplicate_username_rejected(self):
        AuthService.create_user('teacher01','Teacher One','securepass123','GIAO_VIEN')
        with self.assertRaises(ValueError):AuthService.create_user('teacher01','Teacher Two','anotherpass123','GIAO_VIEN')

if __name__=='__main__':unittest.main()
