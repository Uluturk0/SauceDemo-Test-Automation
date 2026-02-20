import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.product_detail_page import ProductDetailPage

# Fixture used to login before each test
@pytest.fixture
def login_setup(setup_driver, test_data):
    driver = setup_driver
    login = LoginPage(driver)
    login.driver.get(test_data["urls"]["base"])
    login.login(test_data["users"]["standard"], test_data["users"]["password"])
    return driver

@pytest.mark.ui
def test_product_detail_navigation(login_setup, test_data):
    """
    Scenario: Verify navigation to product detail page and back.
    Checks if the correct product name is displayed.
    """
    inventory = InventoryPage(login_setup)
    detail_page = ProductDetailPage(login_setup)
    product_name = test_data["products"]["backpack"]

    # 1. Click on product name
    inventory.go_to_product_detail(product_name)

    # 2. Verify detail page content
    assert detail_page.get_product_name() == product_name
    
    # 3. Go back
    detail_page.click_back()
    
    # 4. Verify we are back on inventory
    assert "inventory" in inventory.get_current_url()

@pytest.mark.ui
def test_add_remove_button_state(login_setup, test_data):
    """
    Scenario: Verify 'Add to cart' button changes to 'Remove' 
    and back when clicked.
    """
    inventory = InventoryPage(login_setup)
    product = test_data["products"]["bike_light"]

    # 1. Click Add
    inventory.add_to_cart(product)
    
    # 2. Verify button changed to Remove
    assert inventory.is_remove_button_visible(product) is True

    # 3. Click Remove
    inventory.remove_from_cart(product)

    # 4. Verify button changed back (Remove should NOT be visible)
    # Note: Logic depends on implementation, usually 'Remove' element disappears
    # or is replaced by 'Add to cart'.
    assert inventory.is_remove_button_visible(product) is False

@pytest.mark.regression
def test_cart_persistence_after_logout(setup_driver, test_data):
    """
    Scenario: Verify items remain in cart after logout and re-login.
    """
    driver = setup_driver
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    product = test_data["products"]["backpack"]

    # 1. Login & Add Item
    driver.get(test_data["urls"]["base"])
    login.login(test_data["users"]["standard"], test_data["users"]["password"])
    inventory.add_to_cart(product)
    assert inventory.get_cart_count() == 1

    # 2. Logout
    inventory.logout()

    # Wait until we are back at the login page (Base URL)
    login.wait_for_exact_url(test_data["urls"]["base"])

    # 3. Re-Login
    login.login(test_data["users"]["standard"], test_data["users"]["password"])

    # 4. Verify Cart
    inventory.wait_for_url_contains("inventory")
    assert inventory.get_cart_count() == 1, "Cart should retain items after logout"