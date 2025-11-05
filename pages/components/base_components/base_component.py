from playwright.sync_api import Locator


class BaseComponent:
    def __init__(self, locator: Locator, name: str):
        self.locator = locator
        self.name = name

    def click(self) -> None:
        self.locator.click()

    def __str__(self):
        return f'"{self.name}"'
