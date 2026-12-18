# Selenium + PyTest QA Automation Framework
**By Vibhu N — Software Test Engineer (Manual, API & Automation Testing)**

Automated UI tests for the public demo e-commerce site [SauceDemo](https://www.saucedemo.com/) using Python, Selenium WebDriver and PyTest with Page Object Model (POM).

## Features
- Page Object Model: `pages/` (Login, Inventory, Cart, Checkout, BasePage)
- Explicit waits (WebDriverWait + expected conditions), no hard sleep
- Parametrized negative login tests
- Screenshot on test failure (`screenshots/`)
- HTML report (`reports/report.html`)
- Headless mode option, markers (smoke / regression / login / cart)
- Manual test cases in `docs/Manual_Test_Cases.md`

## Tech Stack
Python 3.10+, Selenium 4, PyTest, pytest-html, webdriver-manager, Chrome

## Setup
```bash
git clone <your-repo-url>
cd selenium-pytest-qa-framework
python -m venv venv
# Windows: venv\Scripts\activate   |   Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

## Run Tests
```bash
pytest                              # all tests + HTML report
pytest --headless                   # headless Chrome
pytest -m smoke                     # smoke only
pytest tests/test_login.py -v       # login module only
pytest -k checkout                  # checkout tests
```
Open `reports/report.html` in browser after run.

## Project Structure
```
config.py          base URL, demo credentials
conftest.py        driver fixture, headless, screenshot on failure
pages/             Page Object classes
tests/             test_login.py, test_cart_checkout.py
docs/              manual test cases, interview guide
test-data/         users.csv
reports/ screenshots/
```

## Test Coverage (10 tests)
Valid login, 5 invalid/locked/empty login cases, add-to-cart badge, remove from cart, checkout complete, checkout missing-info validation.

## Author
Vibhu N | Thoothukudi, Tamil Nadu | vibhu7551@gmail.com
GitHub: github.com/Vibhu7551 | LinkedIn: linkedin.com/in/vibhu-n-b91b16217
