from pages.base_page import BasePage
from locators.main_locators import MainLocators as Locators
from urls import MAIN_URL, PROFILE_URL

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, MAIN_URL)

    def click_profile_link(self):
        self.click(Locators.PROFILE_HEADER_BUTTON)
        self.wait_for_redirect(PROFILE_URL)

    def click_constructor_link(self):
        self.click(Locators.CONSTRUCTOR_BUTTON)

    def click_feed_link(self):
        self.click(Locators.FEED_BUTTON)

    def click_ingredient(self):
        self.click(Locators.INGREDIENT)

    def ingredient_modal_is_opened(self):
        return self.find_element(Locators.MODAL_INGREDIENT).is_displayed()

    def close_ingredient_modal(self):
        self.wait_for_visibility(Locators.MODAL_CLOSE_BUTTON)
        self.click(Locators.MODAL_CLOSE_BUTTON)

    def wait_until_modal_closed(self):
        self.wait_for_invisibility(Locators.MODAL_INGREDIENT)

    def drag_ingredient_to_constructor(self):
        self.visible(Locators.INGREDIENT)
        self.visible(Locators.CONSTRUCTOR_AREA)
        self.drag_and_drop(
            Locators.INGREDIENT,
            Locators.CONSTRUCTOR_AREA
        )

    def get_ingredient_counter(self):
        counter = self.find_element(Locators.INGREDIENT_COUNTER)
        return int(counter.text)
    
    def click_make_order(self):
        self.click(Locators.MAKE_ORDER_BUTTON)
        self.visible(Locators.ORDER_CONFIRMATION_NUMBER)
       
    def order_confirmation_is_displayed(self):
        self.visible(Locators.ORDER_CONFIRMATION_NUMBER)
        return self.find_element(Locators.ORDER_CONFIRMATION_NUMBER).is_displayed()
    
    def get_order_confirmation_number(self):
        self.visible(Locators.ORDER_CONFIRMATION_NUMBER)
        number = '0' + self.find_element(Locators.ORDER_CONFIRMATION_NUMBER).text
        return number
    