
from playwright.sync_api import sync_playwright, expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage

def test_add_product_to_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )

        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        # Login
        login_page = LoginPage(page)
        login_page.login("standard_user", "secret_sauce")

        # Create ProductsPage object
        products_page = ProductsPage(page)

        # Add backpack to cart
        products_page.add_backpack_to_cart()

        # Create CartPage object
        cart_page = CartPage(page)

        # Open cart
        cart_page.open_cart()

        # Verify product in cart
        assert cart_page.get_cart_product_name() == "Sauce Labs Backpack"
        

        print("POM add to cart test passed!")

        browser.close()
