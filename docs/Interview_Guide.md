# Interview Guide — Explain This Project (Simple English)

## 1-Minute Answer: "Tell me about your project"
"I built a Selenium automation framework using Python and PyTest. I tested SauceDemo, a demo e-commerce website. I used Page Object Model, so each page has one class — Login, Inventory, Cart and Checkout. My tests cover login, add to cart, remove from cart and checkout. I used explicit waits, not sleep. If a test fails, screenshot is saved automatically. After run, HTML report is generated. I also wrote manual test cases for same scenarios."

## Common Q&A
**Why Page Object Model?** Locators in one place. If UI changes, fix one file, not all tests. Easy maintenance.
**Implicit vs Explicit wait?** Implicit waits for all elements. Explicit waits for one condition, like element clickable. I used explicit.
**What is fixture in PyTest?** Setup/teardown code. My driver fixture opens Chrome before test and closes after.
**Parametrize?** Same test with many data. I used it for 5 invalid login cases.
**Markers?** Labels like smoke/regression. Run only smoke tests with `pytest -m smoke`.
**Screenshot on failure?** In conftest hook, if test fails, save screenshot with test name.
**Headless?** Browser runs without UI. Faster, used in CI. `pytest --headless`
**How to find element?** By ID, class, CSS selector. ID is best, stable.
**assert?** Check expected vs actual. If fail, test fails.
**Next improvement?** Add API tests, data-driven CSV/Excel, Allure report, Jenkins/GitHub Actions CI, cross-browser.

## Resume Line
Selenium + PyTest Automation Framework — POM-based UI tests for e-commerce demo (login/cart/checkout), explicit waits, parametrized tests, screenshot-on-failure, HTML reporting.
