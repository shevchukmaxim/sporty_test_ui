import allure
from playwright.sync_api import Page
from typing import TYPE_CHECKING

from pages.base_page import BasePage
from pages.screens.search_screen import SearchScreen

if TYPE_CHECKING:
    from pages.stream_page import StreamPage


class SearchPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.screen = SearchScreen(page)

    @allure.step("Search for game: {game_name}")
    def search(self, game_name: str) -> None:
        """
        Search for a game by name

        Args:
            game_name: Name of the game to search for
        """
        self.screen.search_input.click()
        self.screen.search_input.fill(game_name)
        self.screen.search_input.press("Enter")
        self.page.wait_for_load_state("networkidle")

    @allure.step("Open first stream from search results")
    def open_first_stream(self) -> "StreamPage":
        """
        Opens a random stream from the search results

        Returns:
            StreamPage: Instance of StreamPage for the opened stream
        """
        from pages.stream_page import StreamPage
        first_stream = self.screen.stream_cards.locator.first

        if not first_stream:
            raise Exception("No stream cards found in search results")

        first_stream.click()
        stream_page = StreamPage(self.page)
        return stream_page

