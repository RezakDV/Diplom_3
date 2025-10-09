from selenium.webdriver.common.by import By

class ProfileLocators:
    ORDERS_HISTORY_LINK = (By.XPATH, '//a[@href="/account/order-history"]')
    LOGOUT_BUTTON = (By.XPATH, '//button[contains(@class, "Account_button")]')
    LAST_ORDER_NUMBER = (By.XPATH, '(//div[contains(@class, "OrderHistory_textBox")]/p[contains(text(), "#")])[last()]')
    ORDER_HISTORY_LIST = (By.XPATH, '//ul[contains(@class, "OrderHistory_list__")]')
    