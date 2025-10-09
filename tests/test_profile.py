import allure
from pages.profile_page import ProfilePage
from pages.main_page import MainPage
from urls import PROFILE_URL, ORDER_HISTORY_URL, LOGIN_URL

@allure.epic("Личный кабинет")
@allure.feature("Переход")
@allure.title("Переход по клику на 'Личный кабинет'")
def test_navigate_to_profile(driver, login_by_api):
    main_page = MainPage(driver)
    main_page.open()
    main_page.click_profile_link()
    assert driver.current_url == PROFILE_URL

@allure.epic("Личный кабинет")
@allure.feature("История заказов")
@allure.title("Переход в раздел 'История заказов'")
def test_navigate_to_orders_history(driver, login_by_api):
    main_page = MainPage(driver)
    main_page.open()
    main_page.click_profile_link()
    
    profile_page = ProfilePage(driver)
    profile_page.go_to_orders_history()
    assert driver.current_url == ORDER_HISTORY_URL

@allure.epic("Личный кабинет")
@allure.feature("Выход из аккаунта")
@allure.title("Выход по кнопке 'Выход'")
def test_logout_from_profile(driver, login_by_api):
    main_page = MainPage(driver)
    main_page.open()
    main_page.click_profile_link()
    
    profile_page = ProfilePage(driver)
    profile_page.logout()
    profile_page.wait_for_redirect(LOGIN_URL)
    assert driver.current_url == LOGIN_URL
