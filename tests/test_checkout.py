import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

@pytest.fixture
def checkout_setup(setup_driver, test_data):
    """Helper fixture to get us to the checkout page."""
    driver = setup_driver
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    
    driver.get(test_data["urls"]["base"])
    login.login(test_data["users"]["standard"], test_data["users"]["password"])
    inventory.add_to_cart(test_data["products"]["backpack"])
    inventory.go_to_cart()
    
    return driver

@pytest.mark.smoke
def test_end_to_end_purchase(checkout_setup, test_data):
    """
    Scenario: Successful purchase flow.
    Cart -> Checkout Info -> Overview -> Finish -> Verify Success
    """
    cart = CartPage(checkout_setup)
    checkout = CheckoutPage(checkout_setup)
    
    cart.click_checkout()
    
    checkout.fill_information(
        test_data["checkout"]["firstname"],
        test_data["checkout"]["lastname"],
        test_data["checkout"]["zip"]
    )
    checkout.click_continue()
    checkout.click_finish()
    
    assert "THANK YOU" in checkout.get_success_message().upper()

@pytest.mark.regression
def test_checkout_missing_zip_code(checkout_setup, test_data):
    """
    Scenario: Error validation when Zip Code is empty.
    """
    cart = CartPage(checkout_setup)
    checkout = CheckoutPage(checkout_setup)
    
    cart.click_checkout()
    
    # Leave Zip Code empty string ""
    checkout.fill_information(
        test_data["checkout"]["firstname"],
        test_data["checkout"]["lastname"],
        ""
    )
    checkout.click_continue()
    
    error = checkout.get_error_message()
    assert test_data["messages"]["checkout_error"] in error