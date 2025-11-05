import pytest

from settings.tests.search_game_and_open_stream import GAME_TO_SEARCH


@pytest.mark.parametrize("game_to_search", GAME_TO_SEARCH)
def test_search_game_and_open_stream(search_page, game_to_search):
    search_page.search(game_to_search)
    search_page.scroll(direction="down", count=2)
    stream_page = search_page.open_first_stream()
    stream_page.check_that_stream_is_playing()
    stream_page.take_screenshot()

