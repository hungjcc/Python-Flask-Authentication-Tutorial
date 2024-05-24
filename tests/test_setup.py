import unittest
from app import app, db
from flask_bcrypt import generate_password_hash

class BaseTestCase(unittest.TestCase):
    USERNAME = 'testuser'
    PASSWORD = 'testpassword'
    HASHED_PASSWORD = generate_password_hash(PASSWORD).decode('utf-8')
    
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_database.db'
        app.config['WTF_CSRF_ENABLED'] = False  # Disable CSRF for testing
        self.app = app.test_client()
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()
