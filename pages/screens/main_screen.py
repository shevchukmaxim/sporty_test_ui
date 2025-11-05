from playwright.sync_api import Page

from pages.components.base_components import Button


class MainScreen:
    def __init__(self, page: Page):
        self.page = page

    @property
    def search_button(self) -> Button:
        return Button(self.page.locator("//a[@href='/directory']"), name="Search Button")
