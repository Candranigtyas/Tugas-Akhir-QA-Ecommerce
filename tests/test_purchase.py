import pytest
import allure
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

@allure.feature('E-Commerce Flow')
class TestPurchase:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')

    @allure.title('TC-EC-008 s/d 011: Tes Sortir Produk')
    @pytest.mark.parametrize("sort_option", ["az", "za", "lohi", "hilo"])
    def test_sort_products(self, driver, sort_option):
        inv = InventoryPage(driver)
        inv.sort_by(sort_option)
        assert "inventory.html" in driver.current_url

    @allure.title('TC-EC-012: Alur Lengkap Checkout')
    def test_full_checkout(self, driver):
        inv = InventoryPage(driver)
        checkout = CheckoutPage(driver)
        wait = WebDriverWait(driver, 15) # Menggunakan Wait 15 detik

        # 1. Tambah ke keranjang
        inv.add_first_product_to_cart()
        inv.go_to_cart()
        
        # 2. Tunggu sampai form checkout muncul sebelum mengisi info
        wait.until(EC.presence_of_element_located((By.ID, "first-name")))
        checkout.fill_info('Sekar', 'Ayu', '12345')
        checkout.continue_checkout()
        
        # 3. Tunggu sampai tombol finish bisa diklik
        wait.until(EC.element_to_be_clickable((By.ID, "finish")))
        checkout.finish_checkout()
        
        # 4. Verifikasi sukses
        assert checkout.is_order_confirmed()

    from selenium.webdriver.common.by import By

 # TC-004: Verifikasi jumlah produk ada 6
def test_verify_product_count(driver):
    login = SauceDemoLoginPage(driver)
    driver.get("https://www.saucedemo.com")
    login.login('standard_user', 'secret_sauce')
    # Menghitung elemen produk dengan class 'inventory_item'
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(products) == 6