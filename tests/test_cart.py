import pytest
import allure
from pages.login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage

@allure.feature('E-Commerce Flow')
class TestCart: # <--- Wajib diawali "Test"

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')

    @allure.title('TC-EC-006: Tambah produk')
    def test_add_to_cart(self, driver): # <--- Wajib diawali "test_"
        inv = InventoryPage(driver)
        inv.add_first_product_to_cart()
        assert inv.get_cart_count() == 1