from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    # --- Locators ---
    SEARCH_BOX = (By.ID, "inputbar")
    SEARCH_BTN = (By.ID, "btnTopSearch")
    CART_COUNT = (By.ID, "ctl00_lblTotalCartItems")

    FICTION_LINK = (By.LINK_TEXT, "Fiction")
    REQUEST_BOOK_LINK = (By.LINK_TEXT, "Request a Book")
    ABOUT_US_LINK = (By.LINK_TEXT, "About Us")
    LOGOUT_BTN = (By.ID, "ctl00_lnkbtnLogout")

    # --- Methods ---
    def search_for_book(self, book_name):
        self.enter_text(self.SEARCH_BOX, book_name)
        self.click(self.SEARCH_BTN)

    def get_cart_count(self):
        # Returns the number of items in the cart as an integer
        try:
            count_text = self.find_element(self.CART_COUNT).text
            return int(count_text) if count_text.isdigit() else 0
        except:
            return 0

    def click_category_fiction(self):
        self.click(self.FICTION_LINK)

    def click_request_book(self):
        self.click(self.REQUEST_BOOK_LINK)

    def click_about_us(self):
        self.click(self.ABOUT_US_LINK)

    def is_logout_visible(self):
        try:
            return self.find_element(self.LOGOUT_BTN).is_displayed()
        except:
            return False