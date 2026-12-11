
from playwright.sync_api import sync_playwright, expect
from pages.login_page import LoginPage


def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        # Create LoginPage object
        login_page = LoginPage(page)

        # Attempt login with incorrect password
        login_page.login("standard_user", "wrong_password")

        # Verify error message
        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_contain_text(
            "Username and password do not match"
        )

        print("POM invalid login test passed!")

        browser.close()
