from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductPage(BasePage):
    NAME = (By.CSS_SELECTOR, "h1.productname")
    ADD_TO_CART = (By.CSS_SELECTOR, ".productpagecart a.cart")

    def name(self):
        return self.find(self.NAME).text

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)
