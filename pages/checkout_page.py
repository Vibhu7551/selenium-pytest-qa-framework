from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class CheckoutPage(BasePage):
    FIRST=(By.ID,"first-name"); LAST=(By.ID,"last-name"); ZIP=(By.ID,"postal-code"); CONTINUE=(By.ID,"continue"); FINISH=(By.ID,"finish")
    TOTAL=(By.CLASS_NAME,"summary_total_label"); COMPLETE=(By.CLASS_NAME,"complete-header"); ERR=(By.CSS_SELECTOR,"[data-test='error']")
    def fill_info(self,f,l,z): self.type(self.FIRST,f); self.type(self.LAST,l); self.type(self.ZIP,z); self.click(self.CONTINUE)
    def total(self): return self.text(self.TOTAL)
    def finish(self): self.click(self.FINISH)
    def complete_text(self): return self.text(self.COMPLETE)
    def error_text(self): return self.text(self.ERR)
