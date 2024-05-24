from tests.test_setup import BaseTestCase
from app import db, User
from flask_bcrypt import generate_password_hash

class RoutesTestCase(BaseTestCase):
    USERNAME = 'testuser'
    PASSWORD = 'testpassword'
    HASHED_PASSWORD = generate_password_hash(PASSWORD).decode('utf-8')

    def test_dashboard_access_without_login(self):
        response = self.app.get('/dashboard', follow_redirects=True)
        print(response.data)  # Debugging print
        self.assertIn(b'Login Page', response.data)

    def test_dashboard_access_with_login(self):
        user = User(username=self.USERNAME, password=self.HASHED_PASSWORD)
        db.session.add(user)
        db.session.commit()

        self.app.post(
            '/login',
            data=dict(username=self.USERNAME, password=self.PASSWORD, submit='Login'),
            follow_redirects=True
        )

        response = self.app.get('/dashboard', follow_redirects=True)
        print(response.data)  # Debugging print
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Hello you are logged in.', response.data)
