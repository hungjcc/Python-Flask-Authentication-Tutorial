import pytest
from tests.test_setup import BaseTestCase
from app import db, User

class AuthenticationTestCase(BaseTestCase):

    @pytest.mark.integration
    def test_register_and_login(self):
        response = self.app.post(
            '/register',
            data=dict(username=self.USERNAME, password=self.PASSWORD, submit='Register'),
            follow_redirects=True
        )
        assert response.status_code == 200
        user = User.query.filter_by(username=self.USERNAME).first()
        assert user is not None

        response = self.app.post(
            '/login',
            data=dict(username=self.USERNAME, password=self.PASSWORD, submit='Login'),
            follow_redirects=True
        )
        assert response.status_code == 200
        assert b'Dashboard' in response.data