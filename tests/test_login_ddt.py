import pytest
import csv
from pages.login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

# Fungsi untuk membaca CSV
def get_data_from_csv():
    data = []
    # Memastikan path sesuai dengan folder data/user_data.csv
    with open('data/user_data.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data

@pytest.mark.parametrize("user_info", get_data_from_csv())
def test_login_ddt(driver, user_info):
    login = SauceDemoLoginPage(driver)
    driver.get("https://www.saucedemo.com")
    login.login(user_info['username'], user_info['password'])
    
    if user_info['status'] == 'success':
        assert "inventory.html" in driver.current_url
    else:
        # Memastikan ada pesan error muncul saat login gagal
        assert login.get_error_message() != ""
