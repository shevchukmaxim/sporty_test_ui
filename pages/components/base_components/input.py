from pages.components.base_components.base_component import BaseComponent


class Input(BaseComponent):
    def __init__(self, locator, name: str):
        super().__init__(locator, name)

    def fill(self, value: str) -> None:
        self.locator.fill(value)

    def press(self, key: str) -> None:
        self.locator.press(key)
