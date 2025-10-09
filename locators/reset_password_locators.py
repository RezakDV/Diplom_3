from selenium.webdriver.common.by import By

class ResetPasswordLocators:
    TOGGLE_VISIBILITY_ICON = (By.CSS_SELECTOR, "div.input__icon.input__icon-action")
    ACTIVE_PASSWORD_CONTAINER = (By.CSS_SELECTOR, "div.input.input_status_active")
    