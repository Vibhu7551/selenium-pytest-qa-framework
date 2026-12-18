from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import EXPLICIT_WAIT
class BasePage:
    def __init__(self,driver): self.driver=driver; self.wait=WebDriverWait(driver,EXPLICIT_WAIT)
    def find(self,locator): return self.wait.until(EC.visibility_of_element_located(locator))
    def click(self,locator): self.wait.until(EC.element_to_be_clickable(locator)).click()
    def type(self,locator,text):
        e=self.find(locator); e.clear(); e.send_keys(text)
    def text(self,locator): return self.find(locator).text
    def is_visible(self,locator):
        try: return self.find(locator).is_displayed()
        except Exception: return False
