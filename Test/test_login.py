import sys

# Add Page folder to path
sys.path.insert(0, "./Page")

import allure
from allure_commons.types import Severity
from login_page import LoginPage
from inventory_page import InventoryPage

BASE_URL = "https://www.saucedemo.com/"


@allure.feature("Login Test")
@allure.severity(Severity.BLOCKER)
def test_valid_login_standard_user(page):
    """✅ Test 1: Standard User - Valid Login"""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    with allure.step("Open login page"):
        login_page.open_url(BASE_URL)

    with allure.step("Enter valid credentials and login"):
        login_page.perform_login("standard_user", "secret_sauce")  # ✅ Fixed!

    with allure.step("Verify successful login and page content"):
        assert inventory_page.get_page_title() == "Products"
        assert inventory_page.get_product_count() == 6

    print("✅ Test 1 Passed: standard_user logged in successfully")


@allure.feature("Login Test")
@allure.severity(Severity.NORMAL)
def test_invalid_login_wrong_password(page):
    """❌ Test 2: Wrong Password"""
    login_page = LoginPage(page)

    with allure.step("Open login page"):
        login_page.open_url(BASE_URL)

    with allure.step("Enter wrong password and submit"):
        login_page.perform_login("standard_user", "wrong_password")

    with allure.step("Verify error message"):
        assert "Username and password do not match" in login_page.get_error_message()

    print("✅ Test 2 Passed: Wrong password shows error")


@allure.feature("Login Test")
@allure.severity(Severity.CRITICAL)
def test_locked_out_user(page):
    """🔒 Test 3: Locked Out User"""
    login_page = LoginPage(page)

    with allure.step("Open login page"):
        login_page.open_url(BASE_URL)

    with allure.step("Try to login with locked user"):
        login_page.perform_login("locked_out_user", "secret_sauce")

    with allure.step("Verify locked out error message"):
        assert "Sorry, this user has been locked out" in login_page.get_error_message()

    print("✅ Test 3 Passed: locked_out_user shows correct error")


@allure.feature("Login Test")
@allure.severity(Severity.MINOR)
def test_empty_credentials(page):
    """⚠️ Test 4: Empty Username & Password"""
    login_page = LoginPage(page)

    with allure.step("Open login page"):
        login_page.open_url(BASE_URL)

    with allure.step("Submit with empty credentials"):
        login_page.perform_login("", "")

    with allure.step("Verify required field error message"):
        assert "Username is required" in login_page.get_error_message()

    print("✅ Test 4 Passed: Empty fields show error")
