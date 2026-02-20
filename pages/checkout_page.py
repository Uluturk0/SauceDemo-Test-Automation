from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    """Page Object for Checkout steps (Information, Overview, Complete)."""

    # Locators (Step 1: Info)
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    ZIP_INPUT = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    ERROR_MSG = (By.CSS_SELECTOR, "h3[data-test='error']")

    # Locators (Step 2: Overview)
    FINISH_BTN = (By.ID, "finish")

    # Locators (Step 3: Complete)
    SUCCESS_HEADER = (By.CLASS_NAME, "complete-header")

    # Actions
    def fill_information(self, firstname, lastname, zipcode):
        self.type_text(self.FIRST_NAME_INPUT, firstname)
        self.type_text(self.LAST_NAME_INPUT, lastname)
        self.type_text(self.ZIP_INPUT, zipcode)

    def click_continue(self):
        self.click(self.CONTINUE_BTN)

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)

    def click_finish(self):
        self.click(self.FINISH_BTN)
    
    def get_success_message(self):
        return self.get_text(self.SUCCESS_HEADER)