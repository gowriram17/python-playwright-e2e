
from playwright.sync_api import sync_playwright, expect
from pages.login_page import LoginPage


def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        # Create LoginPage object
        login_page = LoginPage(page)

        # Perform login
        login_page.login("standard_user", "secret_sauce")

        # Verify successful login
        expect(page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )

        print("POM valid login test passed!")

        browser.close()
