from selenium.webdriver.common.by import By

class FeedLocators:
    ORDER_CARD = (By.XPATH, '//a[contains(@class, "OrderHistory_link__")]')    
    ORDER_DETAILS_MODAL = (By.XPATH, '//div[contains(@class, "Modal_orderBox__")]')
    ORDER_IN_FEED_NUMBER = (By.XPATH, '//p[contains(@class, "text_type_digits-default")]')
    TOTAL_ORDERS_COUNT_ALL_TIME = (By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p[contains(@class, "OrderFeed_number__")]')
    TOTAL_ORDERS_COUNT_TODAY = (By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p[contains(@class, "OrderFeed_number__")]')
    ORDER_IN_PROGRESS_NUMBER = (By.XPATH, '//ul[contains(@class, "OrderFeed_orderListReady__")]//li[normalize-space(.)!="Все текущие заказы готовы!"]')
