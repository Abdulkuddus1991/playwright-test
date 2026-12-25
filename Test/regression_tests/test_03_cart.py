import sys
from playwright.sync_api import expect
from playwright.sync_api import expect

sys.path.insert(0, "./Page")

from login_page import LoginPage
from product_cart_page import AddToCartPage

import allure
from allure_commons.types import Severity
@allure.feature("Add To Cart")
@allure.severity(Severity.CRITICAL)
def test_add_backpack_to_cart(page):
    with allure.step("Open SauceDemo page"):
        page.goto("https://www.saucedemo.com/")
    with allure.step("Login with standard_user"):
        login_page = LoginPage(page)
        login_page.perform_login("standard_user", "secret_sauce")
    with allure.step("Initialize AddToCart page"):
        cart = AddToCartPage(page)
    with allure.step("Add Sauce Labs Backpack to cart"):
        cart.add_sauce_labs_backpack_to_cart()
    with allure.step("Verify cart badge shows 1 item"):
        expect(page.locator("a[aria-label='Cart, 1 items']")).to_be_visible()

@allure.feature("Add To Cart")
@allure.severity(Severity.CRITICAL)
def test_add_multiple_Item(page):
    with allure.step("Open SauceDemo page"):
        page.goto("https://www.saucedemo.com/")
    with allure.step("Login with standard_user"):
        login_page = LoginPage(page)
        login_page.perform_login("standard_user", "secret_sauce")
    with allure.step("Initialize AddToCart page"):
        cart = AddToCartPage(page)
    with allure.step("Add multiple items to cart"):
        cart.add_multiple_item()
    with allure.step("Verify cart badge shows 2 items"):
        expect(page.locator("a[aria-label='Cart, 2 items']")).to_be_visible()

@allure.feature("Add To Cart")
@allure.severity(Severity.NORMAL)
def test_remove_item(page):
    with allure.step("Open SauceDemo page"):
        page.goto("https://www.saucedemo.com/")
    with allure.step("Login with standard_user"):
        login_page = LoginPage(page)
        login_page.perform_login("standard_user", "secret_sauce")
    with allure.step("Initialize AddToCart page"):
        cart = AddToCartPage(page)
    with allure.step("Remove item from cart"):
        cart.remove_item()
    with allure.step("Verify cart badge shows 1 item"):
        expect(page.locator("a[aria-label='Cart, 1 items']")).to_be_visible()

