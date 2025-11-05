import allure
import pytest
from playwright.sync_api import Page
from pytest import Config, FixtureRequest


@pytest.fixture(scope="session")
def browser_type_launch_args(pytestconfig: Config, request: FixtureRequest) -> dict:
    launch_options = {
        "channel": "chrome",
        "headless": False,
    }
    return launch_options


@pytest.fixture(autouse=True)
def attach_playwright_results(page: Page, request: FixtureRequest):
    """Fixture to perform teardown actions and attach results to Allure report
    on failure.

    Args:
        page (Page): Playwright page object.
        request: Pytest request object.

    """
    yield
    if request.node.rep_call.failed:
        allure.attach(
            page.screenshot(full_page=True),
            name="Screen shot on failure",
            attachment_type=allure.attachment_type.PNG,
        )
