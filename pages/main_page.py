import allure
from playwright.sync_api import Page
from typing import TYPE_CHECKING

from pages.base_page import BasePage
from pages.screens.main_screen import MainScreen

if TYPE_CHECKING:
    from pages.search_page import SearchPage


class MainPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.screen = MainScreen(page)

    @allure.step("Open Search page")
    def open_search_page(self) -> "SearchPage":
        from pages.search_page import SearchPage
        self.screen.search_button.click()
        return SearchPage(self.page)
