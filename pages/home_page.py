from pages.base_page import BasePage
from utilities.read_config import ConfigReader


class HomePage(BasePage):
    """
    Page Object for Amazon Home Page
    """

    # ---------------------------
    # Locators
    # ---------------------------
    def __init__(self, page):
        super().__init__(page)

        self.search_box = page.get_by_placeholder("Search Amazon.in")
        #self.search_button = page.locator("#nav-search-submit-button")
        self.logo = page.locator("#nav-logo-sprites")
        self.account_list = page.locator("#nav-link-accountList")
        self.todays_deals = page.get_by_text("Today's Deals")

    # ---------------------------
    # Actions
    # ---------------------------
    def open_homepage(self):
        self.open(ConfigReader.get_base_url())

    def search_product(self, product_name: str):
        self.fill(self.search_box, product_name)
        self.press(self.search_box, "Enter")

    def click_todays_deals(self):
        self.click(self.todays_deals)

    def hover_account(self):
        self.hover(self.account_list)

    # ---------------------------
    # Validations
    # ---------------------------
    def verify_homepage_loaded(self):
        self.verify_visible(self.logo)
        self.verify_visible(self.search_box)