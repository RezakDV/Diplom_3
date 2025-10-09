from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators as Locators
from urls import LOGIN_URL

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, LOGIN_URL)

    def click_forgot_password_link(self):
        self.click(Locators.FORGOT_PASSWORD_LINK)
        