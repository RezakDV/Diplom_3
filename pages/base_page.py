from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains

class BasePage:
    def __init__(self, driver, URL, timeout=15):
        self.driver = driver
        self.URL = URL
        self.wait = WebDriverWait(driver, timeout)
     
    def find_element(self, locator):
        return self.driver.find_element(*locator)
    
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)
    
    def open(self):
        self.driver.get(self.URL)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def input_text(self, locator, text):
        self.find_element(locator).send_keys(text)

    def wait_for_redirect(self, expected_url):
        self.wait.until(EC.url_to_be(expected_url))

    def visible(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_invisibility(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def is_element_visible(self, locator):
        try:
            return self.find_element(locator).is_displayed()
        except:
            return False

    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        ActionChains(self.driver)\
            .move_to_element(source)\
            .click_and_hold(source)\
            .pause(0.5)\
            .move_to_element(target)\
            .pause(0.5)\
            .release(target)\
            .perform()
        