from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    """
    Page Object for Amazon Search Results Page
    """

    def __init__(self, page):
        super().__init__(page)

        # Locators
        self.results = page.locator("//div[contains(@data-component-type,'s-search-result')]")
        self.first_product = self.results.first
        self.product_titles = page.locator("h2 a span")

    # def __init__(self, page):
    #     super().__init__(page)

    #     self.results = page.locator("div[data-component-type='s-search-result']")

    #     self.first_product = page.locator(
    #         "div[data-component-type='s-search-result'] h2 a"
    #     ).first

    #     self.product_titles = page.locator(
    #         "div[data-component-type='s-search-result'] h2 a span"
    #     )

    # ---------------------------
    # Actions
    # ---------------------------
    def click_first_product(self):
        self.log.info("Clicking first product from search results")

        print("Before Click:", self.page.url)

        self.first_product.scroll_into_view_if_needed()
        self.first_product.click()

        self.page.wait_for_timeout(5000)

        print("After Click:", self.page.url)

    def get_first_product_title(self):
        return self.product_titles.first.text_content()

    # ---------------------------
    # Validations
    # ---------------------------
    def verify_results_visible(self):
        self.log.info("Verifying search results are visible")
        self.verify_visible(self.results.first)

    def verify_results_count(self):
        self.log.info("Verifying at least one search result is displayed")
        assert self.results.count() > 0