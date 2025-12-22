import pytest
from pages.login_page import LoginPage
from utils.config_reader import ConfigReader
from tests.base_test import BaseTest  # Assuming you have a BaseTest class


class TestLogin(BaseTest):

    def test_login_dynamic_env(self):
        """
        TC: Verify login page opens on the correct Environment URL.
        """
        # 1. Instantiate Page Object
        login_page = LoginPage(self.driver)

        # 2. Get Configuration Data
        config = ConfigReader.read_config()
        base_url = config['base_url']

        # Construct the full URL dynamically
        # If env is 'qa', this might be 'https://qa.bookswagon.com/login'
        # If env is 'staging', this might be 'https://www.bookswagon.com/login'
        login_url = f"{base_url}/login"

        # 3. Navigate
        print(f"Testing on Environment: {config.get('qa')}")  # Debug print
        print(f"Navigating to: {login_url}")  # Debug print

        login_page.open_url(login_url)

        # 4. Assertions
        # Verify we are actually on the login page
        assert "login" in self.driver.current_url.lower()

        # Example: Check title (This title works for Bookswagon staging)
        # Note: QA environments might have different titles like "QA - Login"
        expected_title = "Online BookStore"
        assert expected_title in login_page.get_title()