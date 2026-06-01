from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    # Locator
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    FINISH_BTN = (By.ID, "finish") # Pastikan ID ini benar
    SUCCESS_MESSAGE = (By.CLASS_NAME, "complete-header")

    def fill_info(self, fname, lname, zip):
        self.type(self.FIRST_NAME, fname)
        self.type(self.LAST_NAME, lname)
        self.type(self.POSTAL_CODE, zip)

    def continue_checkout(self):
        self.click(self.CONTINUE_BTN)

    def finish_checkout(self):
        # Kita gunakan klik khusus yang menunggu elemen ini muncul
        self.click(self.FINISH_BTN)

    def is_order_confirmed(self):
        # Menunggu sampai pesan sukses muncul
        return self.find_element(self.SUCCESS_MESSAGE).is_displayed()