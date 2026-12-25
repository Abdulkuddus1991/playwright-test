import sys
sys.path.insert(0, "./Page")

from login_page import LoginPage
from product_sorting_page import ProductSorting


def test_01_sort_a_to_z(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    sort_page = ProductSorting(page)
    sort_page.sort_by_a_to_z()
    names = sort_page.get_all_product_names()
    assert names == sorted(names), "Products are NOT sorted A to Z!"
def test_02_sort_z_to_a(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    sort_page = ProductSorting(page)
    sort_page.sort_by_z_to_a()
    names = sort_page.get_all_product_names()
    assert names == sorted(names, reverse=True), "Products are NOT sorted Z to A!"
def test_03_sort_price_low_to_high(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    sort_page = ProductSorting(page)
    sort_page.sort_by_price_low_to_high()
    prices = sort_page.get_all_product_prices()
    assert prices == sorted(prices), "Prices are NOT sorted low to high!"
def test_04_sort_price_high_to_low(page):
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    login_page.perform_login("standard_user", "secret_sauce")
    sort_page = ProductSorting(page)
    sort_page.sort_by_price_high_to_low()
    prices = sort_page.get_all_product_prices()
    assert prices == sorted(prices, reverse=True), "Prices are NOT sorted high to low!"