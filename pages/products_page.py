class ProductsPage:

    def __init__(self, page):
        self.page = page

        # Locators
        self.page_title = page.locator(".title")
        self.product_items = page.locator(".inventory_item")
        self.sort_dropdown = page.locator(".product_sort_container")
        self.product_prices = page.locator(".inventory_item_price")

    # Verify products page title
    def get_page_title(self):
        return self.page_title.text_content()

    # Sort products
    def sort_by_price_low_to_high(self):
        self.sort_dropdown.select_option("lohi")

    # Get product prices
    def get_product_prices(self):
        prices = self.product_prices.all_text_contents()
        return [float(price.replace("$", "")) for price in prices]

    def add_backpack_to_cart(self):
        self.page.locator(
            "#add-to-cart-sauce-labs-backpack"
        ).click()