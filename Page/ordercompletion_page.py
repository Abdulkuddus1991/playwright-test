from playwright.sync_api import Page
from base_page import BasePage

class OrderCompletion(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.T_shirt = "//div[normalize-space()='Sauce Labs Bolt T-Shirt']"
        self.jacket = "//div[normalize-space()='Sauce Labs Fleece Jacket']"
        self.backpack = "//div[normalize-space()='Sauce Labs Backpack']"
        self.add_to_cart = "#add-to-cart"
        self.Cart_badge = ".shopping_cart_badge"
        self.checkOut = "#checkout"
        self.Continue = "#continue"
        self.Finish = "#finish"
        self.Back_to_Homepage = "#back-to-products"

    def single_item_orderCompletion_perform(self):
        self.page.locator(self.T_shirt).click()
        self.page.get_by_role("button", name="Add to cart").click()
        self.page.locator(self.Cart_badge).click()
        self.page.locator(self.checkOut).click()
        self.page.get_by_label("First Name").fill("muhib")
        self.page.get_by_label("Last Name").fill("khan")
        self.page.get_by_label("Zip/Postal Code").fill("123")
        self.page.locator(self.Continue).click()
        self.page.locator(self.Finish).click()
        self.page.locator(self.Back_to_Homepage).click()
        self.page.wait_for_timeout(200)