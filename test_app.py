import unittest
from app import app, db, User, load_user

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_database.db'
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()

    def test_user_creation(self):
        user = User(username='testuser', password='testpassword')
        db.session.add(user)
        db.session.commit()

        u = User.query.filter_by(username='testuser').first()
        self.assertIsNotNone(u)
        self.assertEqual(u.username, 'testuser')

    def test_user_uniqueness(self):
        user1 = User(username='testuser', password='testpassword')
        user2 = User(username='testuser', password='testpassword')
        db.session.add(user1)

        with self.assertRaises(Exception):
            db.session.add(user2)
            db.session.commit()

    def test_load_user(self):
        user = User(username='testuser', password='testpassword')
        db.session.add(user)
        db.session.commit()

        loaded_user = load_user(user.id)
        self.assertEqual(loaded_user, user)

    def test_load_user_nonexistent(self):
        loaded_user = load_user(999)
        self.assertIsNone(loaded_user)

if __name__ == "__main__":
    unittest.main()