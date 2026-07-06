import pytest
from pages.home_page import HomePage


@pytest.mark.smoke
def test_home_page(page):
    """
    Verify Amazon home page.
    """

    home_page = HomePage(page)

    home_page.open_homepage()

    home_page.verify_homepage_loaded()

    home_page.verify_url_contains("amazon")

    home_page.take_screenshot("home_page")

    home_page.log.info("Home page test completed successfully")