from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "index.php?rt=account/login"
    USERNAME = (By.ID, "loginFrm_loginname")
    PASSWORD = (By.ID, "loginFrm_password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[title='Login']")
    ERROR = (By.CSS_SELECTOR, ".alert-error")
    LOGOUT_LINK = (By.CSS_SELECTOR, ".side_account_list a[href*='account/logout']")

    def enter_username(self, username):
        self.type(self.USERNAME, username)

    def enter_password(self, password):
        self.type(self.PASSWORD, password)

    def submit(self):
        self.click(self.LOGIN_BUTTON)

    def is_logged_in(self):
        return self.find(self.LOGOUT_LINK).is_displayed()

    def error_message(self):
        return self.find(self.ERROR).text
