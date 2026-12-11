
from playwright.sync_api import sync_playwright, expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage

def test_checkout_information():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        # Login using LoginPage
        login_page = LoginPage(page)
        login_page.login("standard_user", "secret_sauce")

        # Verify successful login
        expect(page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )

       
        # Create ProductsPage object
        products_page = ProductsPage(page)
        # Add backpack to cart
        products_page.add_backpack_to_cart()

        # Create CartPage object
        cart_page = CartPage(page)

        # Open cart
        cart_page.open_cart()

        # Create CheckoutPage object
        checkout_page = CheckoutPage(page)

        # Start checkout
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

        print("POM checkout test passed!")

