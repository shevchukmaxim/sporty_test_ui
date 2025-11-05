from playwright.sync_api import Page

from pages.components.base_components import Input, Button


class SearchScreen:
    def __init__(self, page: Page):
        self.page = page

    @property
    def search_input(self) -> Input:
        return Input(self.page.locator("//input[@type='search']"), name="Search Input")

    @property
    def stream_cards(self) -> Button:
        return Button(self.page.locator('//button[contains(@class, "tw-link")]'), name="Stream Cards")

