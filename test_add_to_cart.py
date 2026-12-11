from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def test_add_product_to_cart(browser_page):

    page = browser_page

    page.goto("https://www.saucedemo.com/")

    # Login
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")

    # Create ProductsPage object
    products_page = ProductsPage(page)

    # Add backpack to cart
    products_page.add_backpack_to_cart()

    # Verify cart badge
    cart_badge = page.locator(".shopping_cart_badge")
    expect(cart_badge).to_have_text("1")

    # Create CartPage object
    cart_page = CartPage(page)

    # Open cart
    cart_page.open_cart()

    # Verify product in cart
    assert cart_page.get_cart_product_name() == "Sauce Labs Backpack"

    print("Fixture-based add to cart test passed!")