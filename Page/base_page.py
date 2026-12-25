from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open_url(self, url):
        self.page.goto(url)

    def enter_text(self, locator, value):
        self.page.locator(locator).fill(value)

    def click_button(self, locator):
        self.page.locator(locator).click()

    def read_text(self, locator):
        return self.page.locator(locator).text_content()