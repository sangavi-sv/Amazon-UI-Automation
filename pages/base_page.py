from playwright.sync_api import expect
from utilities.logger import Logger
from utilities.screenshot import Screenshot
import re

class BasePage:
    """
    Base class for all pages.
    Contains reusable Playwright actions.
    """

    def __init__(self, page):
        self.page = page
        self.log = Logger.get_logger()

    # ---------------------------
    # Navigation
    # ---------------------------
    def open(self, url: str):
        self.log.info(f"Opening URL: {url}")
        self.page.goto(url)

    # ---------------------------
    # Actions
    # ---------------------------
    def click(self, locator):
        self.log.info(f"Clicking element: {locator}")
        locator.click()

    def fill(self, locator, value: str):
        self.log.info(f"Filling value: {value}")
        locator.fill(value)

    def press(self, locator, key: str):
        self.log.info(f"Pressing key: {key}")
        locator.press(key)

    def hover(self, locator):
        self.log.info("Hovering on element")
        locator.hover()

    def scroll_to(self, locator):
        self.log.info("Scrolling to element")
        locator.scroll_into_view_if_needed()

    # ---------------------------
    # Validations
    # ---------------------------
    def verify_visible(self, locator):
        self.log.info("Verifying element is visible")
        expect(locator).to_be_visible()

    def verify_text(self, locator, text: str):
        self.log.info(f"Verifying text: {text}")
        expect(locator).to_have_text(text)

    def verify_title(self, title: str):
        self.log.info(f"Verifying title: {title}")
        expect(self.page).to_have_title(title)

    def verify_url_contains(self, text: str):
        self.log.info(f"Verifying URL contains: {text}")
        expect(self.page).to_have_url(re.compile(text))

    # ---------------------------
    # Utilities
    # ---------------------------
    def take_screenshot(self, name: str):
        self.log.info(f"Taking screenshot: {name}")
        return Screenshot.take_screenshot(self.page, name)