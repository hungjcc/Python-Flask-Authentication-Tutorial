import unittest
from app import app, db, User, load_user
from flask_bcrypt import generate_password_hash
from flask import url_for, session

class TestApp(unittest.TestCase):
    USERNAME = 'testuser'
    PASSWORD = 'testpassword'
    HASHED_PASSWORD = generate_password_hash(PASSWORD).decode('utf-8')

    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_database.db'
        app.config['WTF_CSRF_ENABLED'] = False
        self.app = app.test_client()
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_user_creation(self):
        user = User(username=self.USERNAME, password=self.HASHED_PASSWORD)
        db.session.add(user)
        db.session.commit()

        u = User.query.filter_by(username=self.USERNAME).first()
        self.assertIsNotNone(u)
        self.assertEqual(u.username, self.USERNAME)

    def test_user_uniqueness(self):
        user1 = User(username=self.USERNAME, password=self.HASHED_PASSWORD)
        db.session.add(user1)
        db.session.commit()

        user2 = User(username=self.USERNAME, password=self.HASHED_PASSWORD)
        db.session.add(user2)

        with self.assertRaises(Exception):
            db.session.commit()

    def test_load_user(self):
        user = User(username=self.USERNAME, password=self.HASHED_PASSWORD)
        db.session.add(user)
        db.session.commit()

        loaded_user = load_user(user.id)
        self.assertEqual(loaded_user, user)

    def test_load_user_nonexistent(self):
        loaded_user = load_user(999)
        self.assertIsNone(loaded_user)

    def test_register(self):
        response = self.app.post(
            '/register',
            data=dict(username=self.USERNAME, password=self.PASSWORD, submit='Register'),
            follow_redirects=True
        )
        # print(response.data)  # Debugging print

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
        # print(response.data)  # Debugging print

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Hello you are logged in.', response.data)

    def test_login_invalid_credentials(self):
        response = self.app.post(
            '/login',
            data=dict(username='nonexistent', password='wrongpassword', submit='Login'),
            follow_redirects=True
        )
        # print(response.data)  # Debugging print

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Login Page', response.data)

    def test_dashboard_access_without_login(self):
        response = self.app.get('/dashboard', follow_redirects=True)
        # print(response.data)  # Debugging print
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
        # print(response.data)  # Debugging print
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Hello you are logged in.', response.data)

    def test_logout(self):
        user = User(username=self.USERNAME, password=self.HASHED_PASSWORD)
        db.session.add(user)
        db.session.commit()

        self.app.post(
            '/login',
            data=dict(username=self.USERNAME, password=self.PASSWORD, submit='Login'),
            follow_redirects=True
        )

        response = self.app.get('/logout', follow_redirects=True)
        # print(response.data)  # Debugging print
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Login Page', response.data)

if __name__ == "__main__":
    unittest.main()
