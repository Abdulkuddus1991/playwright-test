from base_page import BasePage
from playwright.sync_api import Page

class AddToCartPage(BasePage):
        def __init__(self, page: Page):
            super().__init__(page)

            self.sauce_labs_backpack = "//div[normalize-space()='Sauce Labs Backpack']"
            self.cart_badge = ".shopping_cart_badge"
            self.back_to_products="#back-to-products"
            self.sauce_labs_bike_light="//div[normalize-space()='Sauce Labs Bike Light']"
            self.cart_badge_page = "a[aria-label='Cart, 2 items']"
            self.remove="#remove-sauce-labs-backpack"
            self.checkOut="#checkout"



        # ─── ONE Combined Action Method ───
        def add_sauce_labs_backpack_to_cart(self):
            """Select backpack and click Add to Cart — single flow"""
            self.page.locator(self.sauce_labs_backpack).click()
            self.page.get_by_role("button", name="Add to cart").click()
            self.page.wait_for_timeout(2000)
        # ─── Separate Assertion Methods
        def add_multiple_item(self):
            # Item 1: Backpack
            self.page.locator(self.sauce_labs_backpack).click()
            self.page.get_by_role("button", name="Add to cart").click()
            self.page.locator(self.back_to_products).click()
            self.page.locator(self.sauce_labs_bike_light).click()
            self.page.get_by_role("button", name="Add to cart").click()
            self.page.wait_for_timeout(2000)

        def remove_item (self):
            self.page.locator(self.sauce_labs_backpack).click()
            self.page.get_by_role("button", name="Add to cart").click()
            self.page.locator(self.back_to_products).click()
            self.page.locator(self.sauce_labs_bike_light).click()
            self.page.get_by_role("button", name="Add to cart").click()
            self.page.locator(self.cart_badge_page).click()
            self.page.locator(self.remove).click()
            self.page.wait_for_timeout(2000)
