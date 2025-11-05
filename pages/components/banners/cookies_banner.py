import allure
from playwright.sync_api import Page

from pages.components.base_components import Button


class CookiesBanner:
    def __init__(self, page: Page):
        self.page = page

    @property
    def root_locator(self):
        return self.page.locator("//div[contains(@class, 'consent-banner')]").first

    @property
    def accept_button(self) -> Button:
        return Button(self.root_locator.locator("//button[@data-a-target='consent-banner-accept']"),
                        name="Accept Consent Button")

    @allure.step("Accept consent")
    def accept(self) -> None:
        self.accept_button.click()

    def accept_cookies_handler(self) -> None:
        """Handler to automatically accept cookies"""
        self.accept()
