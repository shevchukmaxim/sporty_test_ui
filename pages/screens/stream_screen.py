from playwright.sync_api import Page, Locator


class StreamScreen:
    def __init__(self, page: Page):
        self.page = page

    @property
    def video_player(self) -> Locator:
        """Video player element"""
        return self.page.locator('video')
