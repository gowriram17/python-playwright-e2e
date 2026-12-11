class CartPage:

    def __init__(self, page):
        self.page = page

        # Locators
        self.cart_link = page.locator(".shopping_cart_link")
        self.cart_product_name = page.locator(
        ".cart_item .inventory_item_name"
        )

    # Open cart
    def open_cart(self):
        self.cart_link.click()

    # Get product name in cart
    def get_cart_product_name(self):
        return self.cart_product_name.text_content()