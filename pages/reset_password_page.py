from pages.base_page import BasePage
from locators.reset_password_locators import ResetPasswordLocators as Locators
from urls import RESET_PASSWORD_URL

class ResetPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, RESET_PASSWORD_URL)

    def click_toggle_password_visibility(self):
        self.click(Locators.TOGGLE_VISIBILITY_ICON)

    def is_password_field_highlighted(self):
        self.visible(Locators.ACTIVE_PASSWORD_CONTAINER)
        return True
    