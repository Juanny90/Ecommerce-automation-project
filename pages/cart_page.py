from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    PATH = "index.php?rt=checkout/cart"
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".product-list td.align_left a[href*='product_id']")
    QUANTITY = (By.CSS_SELECTOR, ".product-list input[name^='quantity']")
    UPDATE_BUTTON = (By.ID, "cart_update")
    REMOVE_BUTTON = (By.CSS_SELECTOR, ".product-list a[href*='remove=']")
    CHECKOUT_BUTTON = (By.ID, "cart_checkout1")
    CONTENT = (By.CSS_SELECTOR, ".contentpanel")
    EMPTY_MESSAGE = "Your shopping cart is empty!"

    def product_names(self):
        links = self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_NAMES))
        return [link.text for link in links]

    def quantity(self):
        return self.find(self.QUANTITY).get_attribute("value")

    def change_quantity(self, quantity):
        self.type(self.QUANTITY, quantity)
        self.click_and_wait_reload(self.UPDATE_BUTTON)

    def remove_product(self):
        self.click_and_wait_reload(self.REMOVE_BUTTON)

    def click_and_wait_reload(self, locator):
        button = self.find(locator)
        button.click()
        self.wait.until(EC.staleness_of(button))

    def is_empty(self):
        return self.EMPTY_MESSAGE in self.find(self.CONTENT).text

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
