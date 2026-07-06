import pytest
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from utilities.read_config import ConfigReader


@pytest.mark.search
def test_search_product(page):
    """
    Verify product search functionality on Amazon.
    """

    home_page = HomePage(page)
    search_page = SearchResultsPage(page)

    # Open Amazon
    home_page.open_homepage()

    # Search product from config
    product = ConfigReader.get_search_keyword()
    home_page.search_product(product)

    # Validate results
    search_page.verify_results_visible()
    search_page.verify_results_count()

    # Take screenshot
    search_page.take_screenshot("search_results")

    search_page.log.info("Search product test completed successfully")