import allure
from playwright.sync_api import Page
from typing_extensions import Literal

from pages.components.banners.cookies_banner import CookiesBanner

WAIT_FOR_SUCCESSFUL_ALERT_SEC = 60
SUCCESSFUL_ALERT_POLL_FREQUENCY_SEC = 0.5
DEFAULT_WAIT_TIMEOUT_MS = 15000


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.cookies_banner = CookiesBanner(page)
        self.page.add_locator_handler(self.cookies_banner.root_locator,
                                      self.cookies_banner.accept_cookies_handler)

    @allure.step("Refresh page")
    def refresh_page(self) -> None:
        self.page.reload()

    @allure.step("Navigate to {url}")
    def navigate(self, url) -> None:
        self.page.goto(url)

    @allure.step("Scroll {direction} {count} times")
    def scroll(self, direction: Literal["up", "down"], count: int) -> None:
        # Scroll step in px
        scroll_amount = 100
        delta_y = scroll_amount if direction == "down" else -scroll_amount

        for _ in range(count):
            self.page.mouse.wheel(delta_x=0, delta_y=delta_y)

    @allure.step("Take screenshot: {name}")
    def take_screenshot(self, name: str = "screenshot") -> bytes:
        screenshot = self.page.screenshot()
        allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)
        return screenshot

    def __repr__(self) -> str:
        return self.page.url
