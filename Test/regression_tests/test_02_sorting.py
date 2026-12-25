import sys
sys.path.insert(0, "./Page")

from login_page import LoginPage
from product_sorting_page import ProductSorting
import allure


def test_01_sort_a_to_z(page):
    with allure.step("Open SauceDemo page"):
        page.goto("https://www.saucedemo.com/")
    with allure.step("Login with standard_user"):
        login_page = LoginPage(page)
        login_page.perform_login("standard_user", "secret_sauce")
    with allure.step("Initialize sorting page"):
        sort_page = ProductSorting(page)
    with allure.step("Sort products A to Z"):
        sort_page.sort_by_a_to_z()
    with allure.step("Get product names and verify A-Z sorting"):
        names = sort_page.get_all_product_names()
        assert names == sorted(names), "Products are NOT sorted A to Z!"

def test_02_sort_z_to_a(page):
    with allure.step("Open SauceDemo page"):
        page.goto("https://www.saucedemo.com/")
    with allure.step("Login with standard_user"):
        login_page = LoginPage(page)
        login_page.perform_login("standard_user", "secret_sauce")
    with allure.step("Initialize sorting page"):
        sort_page = ProductSorting(page)
    with allure.step("Sort products Z to A"):
        sort_page.sort_by_z_to_a()
    with allure.step("Get product names and verify Z-A sorting"):
        names = sort_page.get_all_product_names()
        assert names == sorted(names, reverse=True), "Products are NOT sorted Z to A!"

def test_03_sort_price_low_to_high(page):
    with allure.step("Open SauceDemo page"):
        page.goto("https://www.saucedemo.com/")
    with allure.step("Login with standard_user"):
        login_page = LoginPage(page)
        login_page.perform_login("standard_user", "secret_sauce")
    with allure.step("Initialize sorting page"):
        sort_page = ProductSorting(page)
    with allure.step("Sort products price low to high"):
        sort_page.sort_by_price_low_to_high()
    with allure.step("Get product prices and verify low to high sorting"):
        prices = sort_page.get_all_product_prices()
        assert prices == sorted(prices), "Prices are NOT sorted low to high!"

def test_04_sort_price_high_to_low(page):
    with allure.step("Open SauceDemo page"):
        page.goto("https://www.saucedemo.com/")
    with allure.step("Login with standard_user"):
        login_page = LoginPage(page)
        login_page.perform_login("standard_user", "secret_sauce")
    with allure.step("Initialize sorting page"):
        sort_page = ProductSorting(page)
    with allure.step("Sort products price high to low"):
        sort_page.sort_by_price_high_to_low()
    with allure.step("Get product prices and verify high to low sorting"):
        prices = sort_page.get_all_product_prices()
        assert prices == sorted(prices, reverse=True), "Prices are NOT sorted high to low!"