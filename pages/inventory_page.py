from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    # Sesuaikan locator ID tombolnya
    ADD_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    REMOVE_BTN = (By.ID, "remove-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_BTN = (By.ID, "logout_sidebar_link")

    def add_first_product_to_cart(self):
        self.click(self.ADD_BTN)

    def remove_first_product_from_cart(self):
        self.click(self.REMOVE_BTN)

    def get_cart_count(self):
        try:
            return int(self.find(self.CART_BADGE).text)
        except:
            return 0

    def logout(self):
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_BTN)