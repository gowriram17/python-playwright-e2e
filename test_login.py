from playwright.sync_api import expect
from pages.login_page import LoginPage


def test_valid_login(browser_page):

    page = browser_page

    page.goto("https://www.saucedemo.com/")

    # Create LoginPage object
    login_page = LoginPage(page)

    # Perform login
    login_page.login("standard_user", "secret_sauce")

    # Verify successful login
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    print("Fixture-based valid login test passed!")