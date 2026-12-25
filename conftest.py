import pytest
from pytest import hookimpl  # ✅ Missing import added
from playwright.sync_api import sync_playwright
import allure
import os

# Ensure screenshots folder exists
os.makedirs("screenshots", exist_ok=True)


@hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(scope="function")
def page():
    """Provide a fresh browser page for every test"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=800)
        page = browser.new_page()
        yield page
        browser.close()


@pytest.fixture(scope="function", autouse=True)
def capture_screenshot(request, page):
    """📸 Auto-capture screenshot AFTER every test — Passed or Failed"""
    yield  # Let the test run first

    test_name = request.node.name
    img_path = f"screenshots/{test_name}.png"

    try:
        # Save screenshot to file
        page.screenshot(path=img_path, full_page=True)
        print(f"📸 Screenshot saved → {img_path}")

        # Attach to Allure report
        if os.path.exists(img_path):
            allure.attach.file(
                img_path,
                name=f"Screenshot - {test_name}",
                attachment_type=allure.attachment_type.PNG
            )
    except Exception as e:
        # Don't fail the test just because screenshot failed
        print(f"⚠️ Could not capture screenshot: {e}")
