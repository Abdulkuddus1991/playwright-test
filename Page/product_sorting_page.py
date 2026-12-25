
from playwright.sync_api import Page
from base_page import BasePage


class ProductSorting(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        # Locators / Selectors
        self.sort_dropdown = ".product_sort_container"
        self.option_a_to_z = "Name (A to Z)"
        self.option_z_to_a = "Name (Z to A)"
        self.option_low_to_high = "Price (low to high)"
        self.option_high_to_low = "Price (high to low)"

        self.inventory_item_names = page.locator(".inventory_item_name")
        self.inventory_item_prices = page.locator(".inventory_item_price")

    def sort_by_a_to_z(self):
        self.page.locator(self.sort_dropdown).select_option(label=self.option_a_to_z)
        self.page.wait_for_timeout(2000)

    def sort_by_z_to_a(self):
        self.page.locator(self.sort_dropdown).select_option(label=self.option_z_to_a)
        self.page.wait_for_timeout(2000)

    def sort_by_price_low_to_high(self):
        self.page.locator(self.sort_dropdown).select_option(label=self.option_low_to_high)
        self.page.wait_for_timeout(2000)

    def sort_by_price_high_to_low(self):
        self.page.locator(self.sort_dropdown).select_option(label=self.option_high_to_low)
        self.page.wait_for_timeout(2000)

    # Helper methods
    def get_all_product_names(self):
        return self.inventory_item_names.all_text_contents()

    def get_all_product_prices(self):
        raw_prices = self.inventory_item_prices.all_text_contents()
        return [float(p.replace("$", "")) for p in raw_prices]
