from pages.base_page import BasePage
from locators.forgot_password_locators import ForgotPasswordLocators as Locators
from urls import FORGOT_PASSWORD_URL, RESET_PASSWORD_URL

class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, FORGOT_PASSWORD_URL)

    def enter_email(self, email):
        self.click(Locators.EMAIL_INPUT)
        self.input_text(Locators.EMAIL_INPUT, email)

    def click_restore_button(self):
        self.click(Locators.RESTORE_BUTTON)
        self.wait_for_redirect(RESET_PASSWORD_URL)
