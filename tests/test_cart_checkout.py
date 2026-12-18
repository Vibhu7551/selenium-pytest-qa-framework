import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config import VALID_USER,VALID_PASSWORD

@pytest.fixture
def logged_in(driver):
    LoginPage(driver).open().login(VALID_USER,VALID_PASSWORD)
    return driver

@pytest.mark.smoke
@pytest.mark.cart
def test_add_to_cart_badge(logged_in):
    inv=InventoryPage(logged_in); inv.add_backpack()
    assert inv.cart_badge()=="1"
    inv.add_bike_light(); assert inv.cart_badge()=="2"

@pytest.mark.cart
def test_remove_from_cart(logged_in):
    inv=InventoryPage(logged_in); inv.add_backpack(); inv.open_cart()
    cart=CartPage(logged_in); assert cart.item_count()==1
    cart.remove_backpack(); assert cart.item_count()==0

@pytest.mark.smoke
@pytest.mark.regression
def test_checkout_complete(logged_in):
    inv=InventoryPage(logged_in); inv.add_backpack(); inv.open_cart()
    CartPage(logged_in).checkout()
    co=CheckoutPage(logged_in); co.fill_info("Vibhu","N","628001")
    assert "Total:" in co.total()
    co.finish(); assert "Thank you" in co.complete_text()

@pytest.mark.regression
def test_checkout_missing_info(logged_in):
    inv=InventoryPage(logged_in); inv.add_backpack(); inv.open_cart()
    CartPage(logged_in).checkout()
    co=CheckoutPage(logged_in); co.fill_info("","","")
    assert "First Name is required" in co.error_text()
