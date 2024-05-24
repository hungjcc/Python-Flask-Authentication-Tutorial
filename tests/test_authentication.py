from tests.test_setup import BaseTestCase
from app import db, User
from flask_bcrypt import generate_password_hash

class AuthenticationTestCase(BaseTestCase):
    USERNAME = 'testuser'
    PASSWORD = 'testpassword'
    HASHED_PASSWORD = generate_password_hash(PASSWORD).decode('utf-8')

    def test_register(self):
        response = self.app.post(
            '/register',
            data=dict(username=self.USERNAME, password=self.PASSWORD, submit='Register'),
            follow_redirects=True
        )
        print(response.data)  # Debugging print

        self.assertEqual(response.status_code, 200)
        user = User.query.filter_by(username=self.USERNAME).first()
        self.assertIsNotNone(user)

    def test_login(self):
        user = User(username=self.USERNAME, password=self.HASHED_PASSWORD)
        db.session.add(user)
        db.session.commit()

        response = self.app.post(
            '/login',
            data=dict(username=self.USERNAME, password=self.PASSWORD, submit='Login'),
            follow_redirects=True
        )
        print(response.data)  # Debugging print

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Hello you are logged in.', response.data)

    def test_login_invalid_credentials(self):
        response = self.app.post(
            '/login',
            data=dict(username='nonexistent', password='wrongpassword', submit='Login'),
            follow_redirects=True
        )
        print(response.data)  # Debugging print

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Login Page', response.data)
