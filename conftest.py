import os, pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
try:
    from webdriver_manager.chrome import ChromeDriverManager
except ImportError:
    ChromeDriverManager=None

def pytest_addoption(parser):
    parser.addoption("--headless",action="store_true",help="Run Chrome headless")

@pytest.fixture
def driver(request):
    opts=Options()
    if request.config.getoption("--headless") or os.getenv("HEADLESS")=="1":
        opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox"); opts.add_argument("--disable-dev-shm-usage"); opts.add_argument("--window-size=1920,1080")
    if ChromeDriverManager:
        d=webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=opts)
    else:
        d=webdriver.Chrome(options=opts)
    d.implicitly_wait(0)
    yield d
    d.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome=yield; rep=outcome.get_result()
    if rep.when=="call" and rep.failed:
        driver=item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots",exist_ok=True)
            driver.save_screenshot(f"screenshots/{item.name}.png")
