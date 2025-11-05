import allure
from playwright.sync_api import Page

from pages.base_page import BasePage, DEFAULT_WAIT_TIMEOUT_MS
from pages.screens.stream_screen import StreamScreen


class StreamPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.screen = StreamScreen(page)

    @allure.step("Check that stream is playing")
    def check_that_stream_is_playing(self) -> None:
        """
        Verifies that the stream is currently playing by checking:
        1. Video element exists and is visible
        2. Video is not paused
        3. Video has a valid current time
        """
        # Wait for video player to be visible
        self.screen.video_player.wait_for(state="visible", timeout=DEFAULT_WAIT_TIMEOUT_MS)

        # Get the first video element
        video = self.screen.video_player.first

        # Check if video is paused and try to play it
        is_paused = video.evaluate("video => video.paused")
        if is_paused:
            video.evaluate("video => video.play()")
            self.page.wait_for_timeout(1000)
            is_paused = video.evaluate("video => video.paused")

        assert not is_paused, "Video is paused, expected it to be playing"

        # Check if video has a valid current time (greater than 0)
        current_time = video.evaluate("video => video.currentTime")
        assert current_time >= 0, f"Video current time is {current_time}, expected >= 0"

        # Wait a bit and check if time has progressed
        self.page.wait_for_timeout(1000)
        new_time = video.evaluate("video => video.currentTime")
        assert new_time > current_time, "Video time is not progressing, stream may not be playing"

