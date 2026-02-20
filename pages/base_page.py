from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

class BasePage:
    """Parent class for all pages. Contains generic Selenium wrappers."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    def select_by_value(self, locator, value):
        select = Select(self.find(locator))
        select.select_by_value(value)

    def get_current_url(self):
        return self.driver.current_url
    
    def wait_for_url_contains(self, partial_url):
        """Waits until the URL contains the given text (e.g., 'inventory')."""
        self.wait.until(EC.url_contains(partial_url))

    def wait_for_exact_url(self, expected_url):
        """Waits until the URL matches the expected URL exactly."""
        self.wait.until(EC.url_to_be(expected_url))