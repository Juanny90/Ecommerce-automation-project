from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SearchPage(BasePage):
    CONTENT = (By.CSS_SELECTOR, ".contentpanel")
    NO_RESULTS = "There is no product that matches the search criteria."

    def has_no_results_message(self):
        return self.NO_RESULTS in self.find(self.CONTENT).text
