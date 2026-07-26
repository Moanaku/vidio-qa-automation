from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url)

    def wait_for_element(self, selector: str):
        self.page.wait_for_selector(selector)
        
    def get_title(self) -> str:
        return self.page.title()