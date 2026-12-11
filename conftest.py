import pytest
from playwright.sync_api import sync_playwright
import os


@pytest.fixture
def browser_page(request):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=bool(os.getenv("CI")),
            slow_mo=0 if os.getenv("CI") else 1000
        )

        page = browser.new_page()

        yield page

        # Check if the test failed
        if hasattr(request.node, "rep_call"):
            if request.node.rep_call.failed:

                # Create screenshots folder
                os.makedirs("screenshots", exist_ok=True)

                # Take screenshot
                page.screenshot(
                    path=f"screenshots/{request.node.name}.png"
                )

                print(f"Screenshot saved for failed test: {request.node.name}")

        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, f"rep_{report.when}", report)