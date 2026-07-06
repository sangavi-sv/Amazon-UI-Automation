import pytest
from conftest import page
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from utilities.read_config import ConfigReader


@pytest.mark.xfail(reason="Amazon UI changes frequently")
def test_product_details(page):
    """
    Verify product details page functionality.
    """

    home_page = HomePage(page)
    search_page = SearchResultsPage(page)

    # Step 1: Open Amazon
    home_page.open_homepage()

    # Step 2: Search product
    product = ConfigReader.get_search_keyword()
    home_page.search_product(product)

    # Step 3: Validate results
    search_page.verify_results_visible()

    # Step 4: Click first product
    search_page.click_first_product()

    # Step 5: wait for navigation (SAME TAB case)
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(2000)

    # Step 6: Create locators on SAME page
    title_locator = page.locator("#productTitle")
    add_to_cart = page.locator("#add-to-cart-button")

    # Step 7: Assertions
    from playwright.sync_api import expect

    expect(title_locator).to_be_visible()
    expect(add_to_cart).to_be_visible()

    # Step 8: Screenshot
    page.screenshot(path="Screenshots/product_details.png", full_page=True)

    print("Product details test completed successfully")
