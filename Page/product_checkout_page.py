from playwright.sync_api import Page
from base_page import BasePage
class ProductCheckOutPage(BasePage):
     def __init__(self,page:Page):
         super().__init__(page)
         self.sauce_labs_backpack = "//div[normalize-space()='Sauce Labs Backpack']"
         self.cart_badge = ".shopping_cart_badge"
         self.back_to_products = "#back-to-products"
         self.sauce_labs_bike_light = "//div[normalize-space()='Sauce Labs Bike Light']"
         self.cart_badge_page = "a[aria-label='Cart, 2 items']"
         self.remove = "#remove-sauce-labs-backpack"
         self.checkOut = "#checkout"
         self.Continue="#continue"
         self.finish="#finish"

     def checkout_items(self):
             self.page.locator(self.sauce_labs_backpack).click()
             self.page.get_by_role("button", name="Add to cart").click()
             self.page.locator(self.back_to_products).click()
             self.page.locator(self.sauce_labs_bike_light).click()
             self.page.get_by_role("button", name="Add to cart").click()
             self.page.locator(self.cart_badge_page).click()
             self.page.locator(self.checkOut).click()
             self.page.get_by_label("First Name").fill("muhib")
             self.page.get_by_label("Last Name").fill("khan")
             self.page.get_by_label("Zip/Postal Code").fill("123")
             self.page.locator(self.Continue).click()
             self.page.locator(self.finish).click()
             self.page.wait_for_timeout(2000)

     def checkout_items2(self):
             self.page.locator(self.sauce_labs_backpack).click()
             self.page.get_by_role("button", name="Add to cart").click()
             self.page.locator(self.back_to_products).click()
             self.page.locator(self.sauce_labs_bike_light).click()
             self.page.get_by_role("button", name="Add to cart").click()
             self.page.locator(self.cart_badge_page).click()
             self.page.locator(self.checkOut).click()
             self.page.get_by_label("First Name").fill("")
             self.page.get_by_label("Last Name").fill("khan")
             self.page.get_by_label("Zip/Postal Code").fill("")
             self.page.locator(self.Continue).click()

     def checkout_items3(self):
         self.page.locator(self.sauce_labs_backpack).click()
         self.page.get_by_role("button", name="Add to cart").click()
         self.page.locator(self.back_to_products).click()
         self.page.locator(self.sauce_labs_bike_light).click()
         self.page.get_by_role("button", name="Add to cart").click()
         self.page.locator(self.cart_badge_page).click()
         self.page.locator(self.checkOut).click()
         self.page.get_by_label("First Name").fill("muhib")
         self.page.get_by_label("Last Name").fill("")
         self.page.get_by_label("Zip/Postal Code").fill("123")
         self.page.locator(self.Continue).click()

     def checkout_items4(self):
         self.page.locator(self.sauce_labs_backpack).click()
         self.page.get_by_role("button", name="Add to cart").click()
         self.page.locator(self.back_to_products).click()
         self.page.locator(self.sauce_labs_bike_light).click()
         self.page.get_by_role("button", name="Add to cart").click()
         self.page.locator(self.cart_badge_page).click()
         self.page.locator(self.checkOut).click()
         self.page.get_by_label("First Name").fill("muhib")
         self.page.get_by_label("Last Name").fill("khan")
         self.page.get_by_label("Zip/Postal Code").fill("")
         self.page.locator(self.Continue).click()