from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    """Page Object for the Cart (Your Cart) page."""
    
    # Locators
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BTN = (By.ID, "checkout")
    CONTINUE_SHOPPING_BTN = (By.ID, "continue-shopping")

    # Actions
    def get_cart_item_names(self):
        """Returns a list of names of all items in the cart."""
        elements = self.find_all(self.CART_ITEM_NAMES)
        return [e.text for e in elements]

    def click_checkout(self):
        self.click(self.CHECKOUT_BTN)
    
    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BTN)