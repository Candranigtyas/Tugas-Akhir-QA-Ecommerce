import pytest
from pages.login_page import SauceDemoLoginPage
from pages.inventory_page import InventoryPage

# Contoh tes yang benar:
def test_login_success(driver):
    login = SauceDemoLoginPage(driver)
    login.login('standard_user', 'secret_sauce')
    
    inv = InventoryPage(driver)
    assert "inventory.html" in driver.current_url

def test_logout(driver):
    login = SauceDemoLoginPage(driver)
    login.login('standard_user', 'secret_sauce')
    
    inv = InventoryPage(driver)
    inv.logout()
    assert "saucedemo.com" in driver.current_url