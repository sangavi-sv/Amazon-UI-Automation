import pytest
from fixtures.browser_fixture import browser_setup


# ---------------------------
# Page Fixture (main one used in tests)
# ---------------------------
@pytest.fixture()
def page(browser_setup):
    """
    Returns Playwright page object to tests
    """
    browser, context, page = browser_setup
    yield page


# ---------------------------
# Context Fixture (optional use)
# ---------------------------
@pytest.fixture()
def context(browser_setup):
    """
    Returns browser context
    """
    browser, context, page = browser_setup
    yield context


# ---------------------------
# Browser Fixture (optional use)
# ---------------------------
@pytest.fixture()
def browser(browser_setup):
    """
    Returns browser instance
    """
    browser, context, page = browser_setup
    yield browser