import sys
sys.path.insert(0, "./Page")
from playwright.sync_api import expect
from login_page import LoginPage
from product_checkout_page import ProductCheckOutPage
def test_checkout_with_valid_data(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    checkout=ProductCheckOutPage(page)
    checkout.checkout_items()
    expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
def test_checkout_with_empty_firstname_data(page):
        page.goto("https://www.saucedemo.com/")
        login_page = LoginPage(page)
        login_page.perform_login("standard_user", "secret_sauce")
        checkout = ProductCheckOutPage(page)
        checkout.checkout_items2()
        expect(page.locator("[data-test='error']")).to_have_text("Error: First Name is required")
      #  expect(page.locator("[data-test='error']")).to_be_visible()
def test_checkout_with_empty_lastname_data(page):
    page.goto("https://www.saucedemo.com/")
    login_page=LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    checkout=ProductCheckOutPage(page)
    checkout.checkout_items3()
    expect(page.locator("[data-test='error']")).to_have_text("Error: Last Name is required")
def test_checkout_with_empty_postalcode_data(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    checkout = ProductCheckOutPage(page)
    checkout.checkout_items4()
    expect(page.locator("[data-test='error']")).to_have_text("Error: Postal Code is required")