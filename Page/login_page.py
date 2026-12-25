from playwright.sync_api import Page
from base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_locator = "#user-name"
        self.password_locator = "#password"
        self.login_button_locator = "#login-button"
        self.error_message_locator = "[data-test='error']"

    def perform_login(self, username, password):
        self.enter_text(self.username_locator, username)
        self.enter_text(self.password_locator, password)
        self.click_button(self.login_button_locator)

    def get_error_message(self):
        return self.read_text(self.error_message_locator)
