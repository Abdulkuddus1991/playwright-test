import sys
from playwright.sync_api import expect
from playwright.sync_api import expect

sys.path.insert(0, "./Page")

from login_page import LoginPage
from product_cart_page import AddToCartPage  # <-- FIXED IMPORT


def test_add_backpack_to_cart(page):
    # Login
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    # Add to cart
    cart = AddToCartPage(page)  # <-- FIXED CLASS CALL
    cart.add_sauce_labs_backpack_to_cart()
    expect(page.locator("a[aria-label='Cart, 1 items']")).to_be_visible()

def test_add_multiple_Item(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    cart = AddToCartPage(page)
    cart.add_multiple_item()
    expect(page.locator("a[aria-label='Cart, 2 items']")).to_be_visible()
def test_remove_item(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    cart = AddToCartPage(page)
    cart.remove_item()
    expect(page.locator("a[aria-label='Cart, 1 items']")).to_be_visible()
