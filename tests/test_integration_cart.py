import pytest
from tests.base_test import BaseTest
from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.product_page import ProductPage


class TestCartIntegration(BaseTest):

    def test_add_to_cart_updates_header(self):
        home = HomePage(self.driver)
        search = SearchPage(self.driver)
        product = ProductPage(self.driver)

        # 1. Open Home Page
        home.open_url("https://www.bookswagon.com/")

        # Get initial cart count
        initial_count = home.get_cart_count()

        # 2. Search and Select a book
        home.search_for_book("Wings of Fire")
        search.click_first_book()

        # 3. Add to Cart
        product.click_buy_now()

        # 4. Assert Header Update
        # Note: Depending on the site, we might need to wait or navigate back to see the header update
        updated_count = home.get_cart_count()

        assert updated_count == initial_count + 1, "Cart count did not increase!"
