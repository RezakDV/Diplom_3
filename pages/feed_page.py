from pages.base_page import BasePage
from locators.feed_locators import FeedLocators as Locators
from urls import ORDER_FEED_URL

class FeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, ORDER_FEED_URL)
    
    def click_order_card(self):
        self.click(Locators.ORDER_CARD)

    def order_modal_is_opened(self):
        return self.find_element(Locators.ORDER_DETAILS_MODAL).is_displayed()    
    
    def get_total_orders_count_all_time(self) -> int:
        self.visible(Locators.TOTAL_ORDERS_COUNT_ALL_TIME)
        count_text = self.find_element(Locators.TOTAL_ORDERS_COUNT_ALL_TIME).text.strip()
        return int(count_text)
    
    def get_total_orders_count_today(self) -> int:
        self.visible(Locators.TOTAL_ORDERS_COUNT_ALL_TIME)
        count_text = self.find_element(Locators.TOTAL_ORDERS_COUNT_ALL_TIME).text.strip()
        return int(count_text)

    def is_order_in_feed(self, order_number):
        self.visible(Locators.ORDER_IN_FEED_NUMBER) 
        orders_in_progress = self.find_elements(Locators.ORDER_IN_FEED_NUMBER)
        for order in orders_in_progress:
            if order.text == order_number:
                return True
        return False

    def get_order_in_progress_number(self):
        self.visible(Locators.ORDER_IN_PROGRESS_NUMBER)
        number = self.find_element(Locators.ORDER_IN_PROGRESS_NUMBER).text
        return number
    