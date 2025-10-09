from selenium.webdriver.common.by import By

class MainLocators:
    PROFILE_HEADER_BUTTON = (By.XPATH, '//a[@href="/account"]') 
    CONSTRUCTOR_BUTTON = (By.XPATH, '//a[.//p[text()="Конструктор"]]')
    FEED_BUTTON = (By.XPATH, '//p[text()="Лента Заказов"]')
    INGREDIENT = (By.XPATH, '//a[contains(@class, "BurgerIngredient")]')
    MODAL_INGREDIENT = (By.XPATH, '//div[contains(@class, "Modal_modal__container")]')
    MODAL_CLOSE_BUTTON = (By.XPATH, '(//button[contains(@class, "Modal_modal__close")])[1]')
    CONSTRUCTOR_AREA = (By.XPATH, '//ul[contains(@class, "BurgerConstructor_basket__list__")]')
    INGREDIENT_COUNTER = (By.XPATH, '//p[contains(@class, "counter_counter__num")]')
    MAKE_ORDER_BUTTON = (By.XPATH, '//button[text()="Оформить заказ"]')
    ORDER_CONFIRMATION_NUMBER = (By.XPATH, "//h2[contains(@class,'Modal_modal__title') and normalize-space(.)!='9999']")
