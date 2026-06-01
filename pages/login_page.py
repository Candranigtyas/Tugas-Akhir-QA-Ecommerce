from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class SauceDemoLoginPage(BasePage):
    # Locator - Pastikan variabel ini ada di bawah class, sebelum fungsi
    USERNAME_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MSG = (By.XPATH, "//*[@data-test='error']")

    def login(self, username, password):
        self.type(self.USERNAME_FIELD, username)
        self.type(self.PASSWORD_FIELD, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        try:
            wait = WebDriverWait(self.driver, 5)
            element = wait.until(EC.visibility_of_element_located(self.ERROR_MSG))
            return element.text
        except:
            return ""