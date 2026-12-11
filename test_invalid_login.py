from playwright.sync_api import expect
from pages.login_page import LoginPage


def test_invalid_login(browser_page):

    page = browser_page

    page.goto("https://www.saucedemo.com/")

    # Create LoginPage object
    login_page = LoginPage(page)

    # Perform login with incorrect password
    login_page.login("standard_user", "wrong_password")

    # Verify error message
    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        "Username and password do not match"
    )

    print("Fixture-based invalid login test passed!")