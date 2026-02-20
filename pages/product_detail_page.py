from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductDetailPage(BasePage):
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_details_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_details_price")
    BACK_BTN = (By.ID, "back-to-products")

    def get_product_name(self):
        return self.get_text(self.PRODUCT_NAME)

    def get_product_price(self):
        return float(self.get_text(self.PRODUCT_PRICE).replace("$", ""))

    def click_back(self):
        self.click(self.BACK_BTN)