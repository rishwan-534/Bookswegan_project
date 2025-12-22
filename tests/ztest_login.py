import pytest
import  yaml
from tests.base_test import BaseTest
from pages.login_page import LoginPage
from utils.excel_reader import get_data_from_excel

# Load URL config
with open("test_data/test_urls.yaml", "r") as f:
    urls = yaml.safe_load(f)

# Load Data from Excel
test_data = get_data_from_excel("test_data/login_data.xlsx", "Sheet1")


class TestLogin(BaseTest):

    @pytest.mark.parametrize("data", test_data)
    def test_valid_login(self, data):
        login_page = LoginPage(self.driver)

        # 1. Open Login URL
        login_page.open_url(urls['login_page'])

        # 2. Perform Login
        login_page.login(data['username'], data['password'])

        # 3. Assertions (Example: Check if redirected to account page or title changes)
        assert "THIS TITLE DOES NOT EXIST" in login_page.get_title()
