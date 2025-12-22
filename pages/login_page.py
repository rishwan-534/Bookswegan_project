from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.logger import setup_logger

log = setup_logger()

class LoginPage(BasePage):
    # Locators (Update these if Bookswagon changes IDs)
    # Note: These are example IDs based on typical ASP.NET structures or likely IDs.
    # Please inspect the actual page to confirm commonly used IDs like 'ctl00$phBody$SignIn$txtEmail'.
    USERNAME_INPUT = (By.ID, "ctl00_phBody_SignIn_txtEmail")
    PASSWORD_INPUT = (By.ID, "ctl00_phBody_SignIn_txtPassword")
    LOGIN_BTN = (By.ID, "ctl00_phBody_SignIn_btnLogin")
    ERROR_MSG = (By.ID, "ctl00_phBody_SignIn_lblmsg") # Example error label
    FORGOT_PASS_LINK = (By.LINK_TEXT, "Forgot Password?")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, password):
        log.info(f"Attempting login with user: {username}")
        self.enter_text(self.USERNAME_INPUT, username)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BTN)

    def click_forgot_password(self):
        self.click(self.FORGOT_PASS_LINK)