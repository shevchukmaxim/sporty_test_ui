from pages.components.base_components.base_component import BaseComponent


class Button(BaseComponent):
    def __init__(self, locator, name: str):
        super().__init__(locator, name)
