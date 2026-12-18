import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config import VALID_USER,VALID_PASSWORD,LOCKED_USER

@pytest.mark.smoke
@pytest.mark.login
def test_valid_login(driver):
    LoginPage(driver).open().login(VALID_USER,VALID_PASSWORD)
    assert InventoryPage(driver).title()=="Products"
    assert InventoryPage(driver).item_count()==6

@pytest.mark.login
@pytest.mark.parametrize("user,pwd,msg",[
    ("wrong_user",VALID_PASSWORD,"do not match"),
    (VALID_USER,"wrong_pass","do not match"),
    ("","","Username is required"),
    (VALID_USER,"","Password is required"),
    (LOCKED_USER,VALID_PASSWORD,"locked out"),
])
def test_invalid_login(driver,user,pwd,msg):
    page=LoginPage(driver).open(); page.login(user,pwd)
    assert msg in page.error_text()
