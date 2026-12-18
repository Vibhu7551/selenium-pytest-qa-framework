from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class InventoryPage(BasePage):
    TITLE=(By.CLASS_NAME,"title"); ITEMS=(By.CLASS_NAME,"inventory_item"); CART=(By.CLASS_NAME,"shopping_cart_link"); BADGE=(By.CLASS_NAME,"shopping_cart_badge")
    ADD_BACKPACK=(By.ID,"add-to-cart-sauce-labs-backpack"); ADD_BIKE=(By.ID,"add-to-cart-sauce-labs-bike-light")
    SORT=(By.CLASS_NAME,"product_sort_container")
    def title(self): return self.text(self.TITLE)
    def item_count(self): return len(self.driver.find_elements(*self.ITEMS))
    def add_backpack(self): self.click(self.ADD_BACKPACK)
    def add_bike_light(self): self.click(self.ADD_BIKE)
    def cart_badge(self): return self.text(self.BADGE)
    def open_cart(self): self.click(self.CART)
