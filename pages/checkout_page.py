class CheckoutPage:

    def __init__(self, page):
        self.page = page

        # Locators
        self.checkout_button = page.locator("#checkout")
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.finish_button = page.locator("#finish")

    # Start checkout
    def start_checkout(self):
        self.checkout_button.click()

    # Enter customer information
    def enter_customer_info(self, first, last, postal):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()