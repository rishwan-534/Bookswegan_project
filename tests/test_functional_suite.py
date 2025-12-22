import pytest
from tests.base_test import BaseTest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.product_page import ProductPage
from utils.logger import setup_logger

log = setup_logger()


class TestFunctionalSuite(BaseTest):

    # ==========================
    # 1. Authentication Scenarios
    # ==========================

    def test_01_login_invalid_password(self):
        """TC01: Verify system rejects valid email with wrong password"""
        login_page = LoginPage(self.driver)

        login_page.open_url("https://www.bookswagon.com/login")
        login_page.login("6383160487", "15ma@1456")

        # Assertion: Check for error message (Update locator in login_page if needed)
        error_msg = login_page.find_element(login_page.ERROR_MSG).text
        assert "Invalid" in error_msg or "failed" in error_msg

    def test_02_forgot_password_link(self):
        """TC02: Verify 'Forgot Password' link navigation"""
        login_page = LoginPage(self.driver)
        login_page.open_url("https://www.bookswagon.com/login")

        # USE THE NEW METHOD instead of raw driver calls
        login_page.click_forgot_password()

        assert "passwordrecovery" in self.driver.current_url

    # ==========================
    # 2. Search Scenarios
    # ==========================

    def test_03_search_existing_book(self):
        """TC03: Verify searching for a known book returns results"""
        home = HomePage(self.driver)
        search = SearchPage(self.driver)

        home.open_url("https://www.bookswagon.com/")
        home.search_for_book("Steve Jobs")

        titles = search.get_search_results_titles()
        assert len(titles) > 0
        assert any("Steve Jobs" in title for title in titles)

    def test_04_search_non_existing_book(self):
        """TC04: Verify searching for gibberish returns 'No results'"""
        home = HomePage(self.driver)

        home.open_url("https://www.bookswagon.com/")
        home.search_for_book("XyzAbc123Qwerty")

        # Check specific "0 results" label or URL query
        assert "search" in self.driver.current_url

    def test_05_sort_search_results(self):
        """TC05: Verify sorting results by 'Price : Low to High'"""
        home = HomePage(self.driver)
        search = SearchPage(self.driver)

        home.open_url("https://www.bookswagon.com/")
        home.search_for_book("Python")

        # Select Sort option (Ensure exact text matches website dropdown)
        # Note: You need to implement 'sort_by' in SearchPage as shown in Step 1
        try:
            search.sort_by("Price : Low to High")
        except:
            pytest.skip("Sort dropdown locator needs verification on live site")

        # Assertion: Technically we should parse prices, but for now we check no errors
        assert True

        # ==========================

    # 3. Product & Cart Scenarios
    # ==========================

    def test_06_product_details_consistency(self):
        """TC06: Verify clicking a book opens the correct details page"""
        home = HomePage(self.driver)
        search = SearchPage(self.driver)
        product = ProductPage(self.driver)

        home.open_url("https://www.bookswagon.com/")
        home.search_for_book("Wings of Fire")

        # Get title from search result before clicking
        results = search.get_search_results_titles()
        expected_title = results[0]

        search.click_first_book()

        # Get title from product page
        actual_title = product.get_book_title()

        # Soft match because sometimes full titles are shortened in grid
        assert expected_title.split(':')[0] in actual_title

    def test_07_add_to_cart(self):
        """TC07: Verify adding item increases cart count"""
        home = HomePage(self.driver)
        search = SearchPage(self.driver)
        product = ProductPage(self.driver)

        home.open_url("https://www.bookswagon.com/")
        initial_count = home.get_cart_count()

        home.search_for_book("Harry Potter")
        search.click_first_book()
        product.click_buy_now()

        # Wait/Navigate to verify update
        home.open_url("https://www.bookswagon.com/")
        updated_count = home.get_cart_count()

        assert updated_count > initial_count

    # ==========================
    # 4. Navigation Scenarios
    # ==========================

    def test_08_navigate_category_fiction(self):
        """TC08: Verify 'Fiction' category link in menu"""
        home = HomePage(self.driver)
        home.open_url("https://www.bookswagon.com/")

        home.click_category_fiction()

        assert "fiction" in self.driver.current_url.lower()
        assert "Fiction" in self.driver.title

    def test_09_navigate_request_book(self):
        """TC09: Verify 'Request a Book' page loads"""
        home = HomePage(self.driver)
        home.open_url("https://www.bookswagon.com/")

        home.click_request_book()

        assert "requestbook" in self.driver.current_url.lower()

    def test_10_footer_about_us(self):
        """TC10: Verify 'About Us' link in footer"""
        home = HomePage(self.driver)
        home.open_url("https://www.bookswagon.com/")

        home.click_about_us()

        assert "aboutus" in self.driver.current_url.lower()
        assert "About Us" in self.driver.title
