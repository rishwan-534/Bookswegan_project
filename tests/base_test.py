import pytest
from utils.driver_manager import get_driver


class BaseTest:

    @pytest.fixture(scope="function", autouse=True)
    def setup(self, request):
        self.driver = get_driver()
        request.cls.driver = self.driver  # Inject driver into test class
        yield
        self.driver.quit()