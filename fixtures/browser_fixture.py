import pytest
from playwright.sync_api import sync_playwright
from utilities.read_config import ConfigReader
from utilities.logger import Logger


@pytest.fixture(scope="session")
def browser_setup():
    """
    Launch browser using Playwright
    """
    log = Logger.get_logger()
    log.info("Starting Playwright browser session")

    playwright = sync_playwright().start()

    browser_type = ConfigReader.get_browser()
    headless = ConfigReader.is_headless()
    slow_mo = ConfigReader.get_slow_mo()
    viewport = ConfigReader.get_viewport()

    browser = getattr(playwright, browser_type).launch(
        headless=headless,
        slow_mo=slow_mo
    )

    context = browser.new_context(
        viewport=viewport
    )

    page = context.new_page()

    yield browser, context, page

    log.info("Closing browser session")
    context.close()
    browser.close()
    playwright.stop()