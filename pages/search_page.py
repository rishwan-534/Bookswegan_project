from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class SearchPage(BasePage):
    # --- Locators ---
    # Note: Use a generic locator that finds all book titles in the grid
    BOOK_TITLES = (By.CSS_SELECTOR, ".book-title a")
    SORT_DROPDOWN = (By.ID, "ddlSort")
    # Verified: Bookswagon often uses this class or ID for 'no results'
    # If this fails, inspect the page for "0 results found" text container
    NO_RESULT_MSG = (By.ID, "ctl00_phBody_lblMsg")

    # --- Methods ---
    def get_search_results_titles(self):
        # Returns a list of text titles from the results
        elements = self.driver.find_elements(*self.BOOK_TITLES)
        return [element.text for element in elements]

    def click_first_book(self):
        # Clicks the first book in the results
        elements = self.driver.find_elements(*self.BOOK_TITLES)
        if elements:
            elements[0].click()
        else:
            raise Exception("No books found in search results.")

    def sort_by(self, visible_text):
        # Selects an option from the dropdown
        element = self.find_element(self.SORT_DROPDOWN)
        dropdown = Select(element)
        dropdown.select_by_visible_text(visible_text)

    def get_no_result_message(self):
        try:
            return self.find_element(self.NO_RESULT_MSG).text
        except:
            return ""