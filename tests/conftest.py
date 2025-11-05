import pytest
from playwright.sync_api import Page, Browser, Playwright

from pages.main_page import MainPage
from pages.search_page import SearchPage


@pytest.fixture(scope="session")
def browser_context_args(playwright: Playwright):
    device = playwright.devices["iPhone 14"]
    return {
        **device
    }


@pytest.fixture(scope="function")
def page(browser: Browser, browser_context_args):
    context = browser.new_context(**browser_context_args)
    page = context.new_page()
    yield page
    page.close()
    context.close()


@pytest.fixture(scope="function")
def main_page(page: Page, base_url: str) -> MainPage:
    page.goto(base_url)
    return MainPage(page)


@pytest.fixture(scope="function")
def search_page(main_page: MainPage) -> SearchPage:
    search_page = main_page.open_search_page()
    return search_page

