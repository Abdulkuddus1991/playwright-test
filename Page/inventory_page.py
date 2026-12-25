
from playwright.sync_api import Page
from base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page_title_locator = ".title"
        self.product_items_locator = ".inventory_item"

    def get_page_title(self):
        return self.read_text(self.page_title_locator)

    def get_product_count(self):
        return self.page.locator(self.product_items_locator).count()
