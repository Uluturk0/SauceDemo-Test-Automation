import pytest
from pages.login_page import LoginPage

@pytest.mark.smoke
def test_valid_login(setup_driver, test_data):
    driver = setup_driver
    login = LoginPage(driver)
    driver.get(test_data["urls"]["base"])
    
    login.login(test_data["users"]["standard"], test_data["users"]["password"])
    assert "inventory" in driver.current_url

@pytest.mark.regression
def test_locked_out_user(setup_driver, test_data):
    driver = setup_driver
    login = LoginPage(driver)
    driver.get(test_data["urls"]["base"])
    
    login.login(test_data["users"]["locked"], test_data["users"]["password"])
    error_message = login.get_error_message().lower()
    assert "epic sadface" in error_message