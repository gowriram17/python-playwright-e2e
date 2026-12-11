# Python Playwright End-to-End Testing

## Project Overview
This project contains automated end-to-end (E2E) tests for the [SauceDemo](https://www.saucedemo.com/) website using Python, Playwright, and Pytest.

The project follows the **Page Object Model (POM)** design pattern to improve code organization, reusability, and maintainability.

## Technologies Used
- Python
- Playwright
- Pytest
- Pytest HTML Reports

## Project Structure

```text
python-playwright-e2e/
│
├── pages/
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── test_login.py
├── test_invalid_login.py
├── test_products.py
├── test_sorting.py
├── test_add_to_cart.py
├── test_checkout.py
│
├── browser_check.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Test Scenarios

1. Verify successful login.
2. Verify login with invalid credentials.
3. Verify products page and product count.
4. Verify sorting products by price (low to high).
5. Verify adding a product to the shopping cart.
6. Verify checkout information submission.

## Installation

Clone the repository:

```bash
git clone https://github.com/gowriram17/python-playwright-e2e.git
```

Navigate to the project directory:

```bash
cd python-playwright-e2e
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright Chromium:

```bash
playwright install chromium
```

## Run Tests

Run all tests:

```bash
pytest -v -s
```

Run a specific test:

```bash
pytest -v -s test_login.py
```

## Test Results

All 6 automated test cases passed successfully during the latest full test run.

## Design Pattern

This project uses the Page Object Model (POM).

Page classes contain page locators and reusable actions, while test files contain test steps and assertions.

## Author
Gowri