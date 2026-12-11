from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_sort_products_by_price_low_to_high(browser_page):

    page = browser_page

    page.goto("https://www.saucedemo.com/")

    # Login
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")

    # Create ProductsPage object
    products_page = ProductsPage(page)

    # Sort products by price
    products_page.sort_by_price_low_to_high()

    # Get sorted prices
    prices = products_page.get_product_prices()

    # Verify ascending order
    assert prices == sorted(prices)

    print("Fixture-based sorting test passed!")
    print("Sorted prices:", prices)