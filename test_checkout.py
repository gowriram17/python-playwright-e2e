from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout_information(browser_page):

    page = browser_page

    page.goto("https://www.saucedemo.com/")

    # Login
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")

    # Verify successful login
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Add backpack to cart
    products_page = ProductsPage(page)
    products_page.add_backpack_to_cart()

    # Open cart
    cart_page = CartPage(page)
    cart_page.open_cart()

    # Start checkout
    checkout_page = CheckoutPage(page)
    checkout_page.start_checkout()

    # Enter customer information
    checkout_page.enter_customer_info(
        "Gowri",
        "Kumar",
        "48104"
    )

    # Verify checkout overview page
    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )

    print("Fixture-based checkout test passed!")