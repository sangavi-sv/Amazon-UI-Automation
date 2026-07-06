# Playwright Automation Framework (Python)

A production-ready UI Automation Framework built using **Playwright**, **Python**, and **Pytest** following industry-standard automation practices.

## Features

* Playwright with Python
* Pytest Test Runner
* Page Object Model (POM)
* Configurable Test Data
* Logging
* HTML Reports
* Screenshots on Execution
* Custom Utilities
* Fixtures using `conftest.py`
* Cross-browser support
* Easy to maintain and extend

---

## Tech Stack

* Python 3.14
* Playwright
* Pytest
* Pytest HTML Report
* Allure Report
* Logging
* ConfigParser

---

## Project Structure

```
playwright-framework/
│
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   └── search_results_page.py
│
├── tests/
│   ├── test_home_page.py
│   ├── test_search_product.py
│   └── test_product_details.py
│
├── utilities/
│   ├── logger.py
│   └── read_config.py
│
├── config/
│   └── config.ini
│
├── Logs/
├── Reports/
├── Screenshots/
├── pytest.ini
├── conftest.py
├── requirements.txt
└── README.md
```

---

## Framework Design

The framework follows the **Page Object Model (POM)** design pattern.

Each page contains:

* Page locators
* Page actions
* Page validations

This keeps tests clean, reusable, and easy to maintain.

---

## Test Scenarios

### Home Page

* Open Amazon
* Verify homepage loads successfully
* Verify page title
* Verify URL

### Search Product

* Search for a product
* Verify search results
* Validate results are displayed

### Product Details

* Open the first product from search results
* Verify product title
* Verify "Add to Cart" button

> **Note:** This test is marked with `@pytest.mark.xfail` because Amazon frequently changes its UI and product navigation behavior. The framework implementation is correct, but this scenario may fail depending on dynamic changes on the website.

---

## Running the Tests

Run all tests:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

Run smoke tests:

```bash
pytest -m smoke
```

Run regression tests:

```bash
pytest -m regression
```

Generate HTML report:

```bash
pytest --html=Reports/report.html
```

---

## Reports

The framework supports:

* HTML Reports
* Console Logs
* Screenshots

---

## Design Principles

* Clean Code
* Reusable Components
* Maintainable Architecture
* Explicit Waits
* Playwright Locators
* Minimal Hardcoded Values
* Config Driven Execution

---

## Notes

This project is intended for learning and demonstrating Playwright automation best practices.

The Product Details test is intentionally marked as **Expected Failure (xfail)** because Amazon's UI, DOM structure, and navigation behavior change frequently. This prevents intermittent failures while preserving the example test case.

---