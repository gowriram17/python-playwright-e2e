from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_products_page(browser_page):

    page = browser_page

    page.goto("https://www.saucedemo.com/")

    # Login
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")

    # Create ProductsPage object
    products_page = ProductsPage(page)

    # Verify products page title
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(products_page.page_title).to_have_text("Products")

    # Verify product count
    expect(products_page.product_items).to_have_count(6)

    print("Fixture-based products test passed!")