from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductPage(BasePage):
    # Locators
    BUY_NOW_BTN = (By.XPATH, "//input[@value='Buy Now']")
    BOOK_TITLE_HEADER = (By.CSS_SELECTOR, "h1") # The main title on the details page

    def get_book_title(self):
        return self.find_element(self.BOOK_TITLE_HEADER).text

    def click_buy_now(self):
        self.click(self.BUY_NOW_BTN)