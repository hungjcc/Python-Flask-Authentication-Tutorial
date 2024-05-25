import pytest
from tests.test_setup import BaseTestCase

class AuthenticationTestCase(BaseTestCase):

    @pytest.mark.smoke
    def test_home_page_loads(self):
        response = self.app.get('/', follow_redirects=True)
        assert response.status_code == 200
        assert b'Home' in response.data