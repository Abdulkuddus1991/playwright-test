import sys
sys.path.insert(0, "./Page")
from playwright.sync_api import expect
from login_page import LoginPage
from ordercompletion_page import OrderCompletion
import allure
@allure.title("Order completion with single item")
def test_completion_with_single_item(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    completion = OrderCompletion(page)
    completion.single_item_orderCompletion_perform()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")