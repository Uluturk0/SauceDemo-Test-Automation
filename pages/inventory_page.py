from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    # Locators
    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    
    # Dynamic Locator Helper
    def get_add_to_cart_btn(self, product_name):
        formatted_name = product_name.lower().replace(" ", "-")
        return (By.ID, f"add-to-cart-{formatted_name}")

    def get_remove_btn(self, product_name):
        formatted_name = product_name.lower().replace(" ", "-")
        return (By.ID, f"remove-{formatted_name}")

    def get_product_title_link(self, product_name):
        return (By.XPATH, f"//div[text()='{product_name}']")

    # Actions
    def add_to_cart(self, product_name):
        self.click(self.get_add_to_cart_btn(product_name))

    def remove_from_cart(self, product_name):
        self.click(self.get_remove_btn(product_name))
        
    def go_to_product_detail(self, product_name):
        self.click(self.get_product_title_link(product_name))

    def go_to_cart(self):
        self.click(self.CART_LINK)

    def sort_by(self, option_value):
        """Options: az, za, lohi, hilo"""
        self.select_by_value(self.SORT_DROPDOWN, option_value)

    def get_all_prices(self):
        elements = self.find_all(self.ITEM_PRICES)
        return [float(e.text.replace("$", "")) for e in elements]

    def get_cart_count(self):
        # The badge might not appear if the basket is empty, so try-except
        try:
            return int(self.get_text(self.CART_BADGE))
        except:
            return 0

    def logout(self):
        self.click(self.BURGER_MENU)
        self.find(self.LOGOUT_LINK)
        self.click(self.LOGOUT_LINK)
    
    # Button State Check (For UI Test)
    def is_remove_button_visible(self, product_name):
        try:
            return self.find(self.get_remove_btn(product_name)).is_displayed()
        except:
            return False