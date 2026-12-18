from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import BASE_URL
class LoginPage(BasePage):
    USER=(By.ID,"user-name"); PASS=(By.ID,"password"); BTN=(By.ID,"login-button"); ERR=(By.CSS_SELECTOR,"[data-test='error']")
    def open(self): self.driver.get(BASE_URL); return self
    def login(self,u,p): self.type(self.USER,u); self.type(self.PASS,p); self.click(self.BTN)
    def error_text(self): return self.text(self.ERR)
