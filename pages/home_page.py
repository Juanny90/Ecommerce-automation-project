from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class HomePage(BasePage):
    TITLE = "A place to practice your automation skills!"
    SEARCH_BOX = (By.ID, "filter_keyword")

    def is_displayed(self):
        return self.driver.title == self.TITLE

    def search(self, product_name):
        self.type(self.SEARCH_BOX, product_name + Keys.ENTER)

    def select_product(self, product_name):
        self.click((By.CSS_SELECTOR, f'a.prdocutname[title="{product_name}"]'))
