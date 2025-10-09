import allure
from pages.main_page import MainPage
from urls import ORDER_FEED_URL, MAIN_URL

@allure.epic("Основной функционал")
@allure.feature("Навигация")
@allure.title("Переход по кнопке 'Конструктор'")
def test_navigate_to_constructor(driver):
    page = MainPage(driver)
    page.open()
    page.click_constructor_link()       
    assert driver.current_url.rstrip("/") == MAIN_URL.rstrip("/")


@allure.epic("Основной функционал")
@allure.feature("Навигация")
@allure.title("Переход по кнопке 'Лента заказов'")
def test_navigate_to_order_feed(driver):
    page = MainPage(driver)
    page.open()
    page.click_feed_link()
    assert driver.current_url == ORDER_FEED_URL


@allure.epic("Основной функционал")
@allure.feature("Всплывающее окно ингредиента")
@allure.title("Клик по ингредиенту открывает модальное окно с деталями")
def test_open_ingredient_modal(driver):
    page = MainPage(driver)
    page.open()
    page.click_ingredient()
    assert page.ingredient_modal_is_opened()

@allure.epic("Основной функционал")
@allure.feature("Всплывающее окно ингредиента")
@allure.title("Закрытие всплывающего окна ингредиента по кнопке 'крестик'")
def test_close_ingredient_modal(driver):
    page = MainPage(driver)
    page.open()
    page.click_ingredient()
    page.close_ingredient_modal()
    page.wait_until_modal_closed()
    assert not page.ingredient_modal_is_opened()


@allure.epic("Основной функционал")
@allure.feature("Счётчик ингредиента")
@allure.title("При добавлении ингредиента счётчик увеличивается")
def test_ingredient_counter_increases(driver):
    page = MainPage(driver)
    page.open()
    page.drag_ingredient_to_constructor()
    assert page.get_ingredient_counter() > 0


@allure.epic("Основной функционал")
@allure.feature("Оформление заказа")
@allure.title("Залогиненный пользователь может оформить заказ")
def test_authenticated_user_can_make_order(driver, login_by_api):
    page = MainPage(driver)
    page.open()
    page.drag_ingredient_to_constructor()
    page.click_make_order()
    assert page.order_confirmation_is_displayed
