import pytest
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

@allure.feature('E-Commerce Flow')
class TestE2ECheckout:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        # Membuka website dan login
        driver.get("https://www.saucedemo.com")
        login = SauceDemoLoginPage(driver)
        login.login('standard_user', 'secret_sauce')

    @allure.title('TC-EC-012: Alur Lengkap E2E Checkout')
    def test_e2e_checkout(self, driver):
        inv = InventoryPage(driver)
        checkout = CheckoutPage(driver)
        # Wait utama untuk alur tes
        wait = WebDriverWait(driver, 20)

        # --- JARING PENGAMAN (LEBIH PRESISI) ---
        # Menunggu singkat hanya untuk pop-up keamanan Google
        try:
            wait_popup = WebDriverWait(driver, 5)
            # Mencari tombol "OK" pada pop-up "Change your password"
            ok_btn = wait_popup.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'OK')]")))
            ok_btn.click()
            print("Pop-up keamanan berhasil dilewati.")
        except:
            # Jika tidak ada pop-up, robot langsung lanjut tanpa jeda 20 detik
            pass

        # 1. Tambah produk ke keranjang
        inv.add_first_product_to_cart()
        inv.go_to_cart()
        
        # 2. Isi data checkout
        wait.until(EC.visibility_of_element_located((By.ID, "first-name")))
        checkout.fill_info('Sekar', 'Ayu', '12345')
        checkout.continue_checkout()
        
        # 3. Tunggu sampai halaman konfirmasi (summary) muncul
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "summary_info")))
        
        # 4. Klik tombol finish
        wait.until(EC.element_to_be_clickable((By.ID, "finish")))
        checkout.finish_checkout()
        
        # 5. Verifikasi sukses
        assert checkout.is_order_confirmed()

    # TC-009: Checkout gagal (nama kosong)
def test_checkout_failed_empty_name(driver):
    inv = InventoryPage(driver)
    checkout = CheckoutPage(driver)
    inv.add_first_product_to_cart()
    inv.go_to_cart()
    checkout.continue_checkout() # Klik lanjut tanpa isi data
    # Pastikan muncul error
    assert "Error" in driver.page_source

# TC-010: Verifikasi total harga di halaman summary
def test_verify_total_price(driver):
    inv = InventoryPage(driver)
    checkout = CheckoutPage(driver)
    inv.add_first_product_to_cart()
    inv.go_to_cart()
    checkout.fill_info('Sekar', 'Ayu', '12345')
    checkout.continue_checkout()
    # Pastikan ada elemen total harga
    total = driver.find_element(By.CLASS_NAME, "summary_total_label").text
    assert "Total" in total