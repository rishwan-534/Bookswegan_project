import pytest
from tests.base_test import BaseTest
from pages.home_page import HomePage
from pages.search_page import SearchPage


class TestSearch(BaseTest):

    @pytest.mark.parametrize("book_name", ["Harry Potter", "Python Programming"])
    def test_search_functionality(self, book_name):
        home = HomePage(self.driver)
        search_page = SearchPage(self.driver)

        # 1. Open Home Page
        home.open_url("https://www.bookswagon.com/")

        # 2. Search for book
        home.search_for_book(book_name)

        # 3. Verify Results
        titles = search_page.get_search_results_titles()

        # Assertion: Check if at least one book contains the search term
        assert any(book_name.lower() in title.lower() for title in titles), \
            f"No book found with name {book_name}"