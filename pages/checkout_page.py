from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    GUEST_OPTION = (By.ID, "accountFrm_accountguest")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, ".contentpanel button[title='Continue']")
    FIRST_NAME = (By.ID, "guestFrm_firstname")
    REGION = (By.ID, "guestFrm_zone_id")
    CONFIRM_BUTTON = (By.ID, "checkout_btn")

    def continue_as_guest(self):
        self.click(self.GUEST_OPTION)
        self.click(self.CONTINUE_BUTTON)

    def is_guest_form_displayed(self):
        return self.find(self.FIRST_NAME).is_displayed()

    def fill_guest_form(self, data, region):
        for field, value in data.items():
            self.type((By.ID, f"guestFrm_{field}"), value)
        # Las regiones se cargan por AJAX después de abrir el formulario.
        option = (By.XPATH, f"//select[@id='guestFrm_zone_id']/option[normalize-space()='{region}']")
        self.wait.until(EC.presence_of_element_located(option))
        Select(self.find(self.REGION)).select_by_visible_text(region)
        self.click(self.CONTINUE_BUTTON)

    def can_confirm_order(self):
        return self.find(self.CONFIRM_BUTTON).is_displayed()
