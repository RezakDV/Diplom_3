from pages.base_page import BasePage
from locators.profile_locators import ProfileLocators as Locators
from urls import PROFILE_URL, ORDER_HISTORY_URL

class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, PROFILE_URL)

    def click_profile_link(self):
        self.click(Locators.PROFILE_LINK)
    
    def go_to_orders_history(self):
        self.click(Locators.ORDERS_HISTORY_LINK)
        self.wait_for_redirect(ORDER_HISTORY_URL)
        self.visible(Locators.ORDER_HISTORY_LIST)
    
    def logout(self):
        self.click(Locators.LOGOUT_BUTTON)
    
    def scroll_to_last_order(self):
        self.scroll_to_element(Locators.LAST_ORDER_NUMBER)

    def get_last_order_number(self):
        return self.find_element(Locators.LAST_ORDER_NUMBER).text.strip()
    