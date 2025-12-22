from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import setup_logger

log = setup_logger()

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open_url(self, url):
        log.info(f"Opening URL: {url}")
        self.driver.get(url)

    def find_element(self, by_locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(by_locator))
            return element
        except Exception as e:
            log.error(f"Element not found: {by_locator}. Error: {e}")
            raise e

    def click(self, by_locator):
        log.info(f"Clicking element: {by_locator}")
        self.find_element(by_locator).click()

    def enter_text(self, by_locator, text):
        log.info(f"Entering text '{text}' into {by_locator}")
        element = self.find_element(by_locator)
        element.clear()
        element.send_keys(text)

    # --- ADD THIS METHOD BELOW ---
    def get_title(self):
        log.info(f"Getting page title: {self.driver.title}")
        return self.driver.title