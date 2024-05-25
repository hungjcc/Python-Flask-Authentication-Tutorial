import timeit
import pytest
import threading
from tests.test_setup import BaseTestCase

class AuthenticationTestCase(BaseTestCase):

    @pytest.mark.stress
    def test_register_stress(self):
        num_threads = 100
        threads = []

        for i in range(num_threads):
            t = threading.Thread(target=self.register_request)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

    def register_request(self):
        start_time = timeit.default_timer()
        response = self.app.post(
            '/register',
            data=dict(username=self.USERNAME, password=self.PASSWORD, submit='Register'),
            follow_redirects=True
        )
        end_time = timeit.default_timer()
        execution_time = end_time - start_time
        print(f"Register executed in: {execution_time}sec")