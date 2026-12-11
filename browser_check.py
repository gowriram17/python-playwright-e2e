from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False,
        slow_mo=1000
    )

    page = browser.new_page()

    page.goto("https://www.saucedemo.com/")

    print("Browser opened successfully!")

    input("Press Enter to close the browser...")

    browser.close()