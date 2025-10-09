import allure

from pages.feed_page import FeedPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage

@allure.epic("Лента заказов")
@allure.feature("Просмотр заказа")
@allure.title("Всплывающее окно с деталями заказа открывается по клику")
def test_order_modal_opens(driver):
    page = FeedPage(driver)
    page.open()
    page.click_order_card()

    assert page.order_modal_is_opened()

@allure.epic("Лента заказов")
@allure.feature("История заказов")
@allure.title("Заказ из истории отображается в ленте заказов")
def test_user_order_appears_in_feed(driver, login_by_api):
    main_page = MainPage(driver)
    main_page.open()
    main_page.drag_ingredient_to_constructor()
    main_page.click_make_order()
    main_page.open()
    main_page.click_profile_link()   
    
    profile_page = ProfilePage(driver)
    profile_page.go_to_orders_history()
    profile_page.scroll_to_last_order()
    latest_order_number = profile_page.get_last_order_number()
    feed_page = FeedPage(driver)

    assert feed_page.is_order_in_feed(latest_order_number)

@allure.epic("Лента заказов")
@allure.feature("Счётчик заказов")
@allure.title("Счётчик 'Выполнено за всё время' увеличивается после нового заказа")
def test_total_orders_counter_all_time_increases(driver, login_by_api):
    feed_page = FeedPage(driver)
    feed_page.open()
    before_count = feed_page.get_total_orders_count_all_time()

    main_page = MainPage(driver)
    main_page.open()
    main_page.drag_ingredient_to_constructor()
    main_page.click_make_order()

    feed_page.open()
    after_count = feed_page.get_total_orders_count_all_time()

    assert before_count < after_count

@allure.epic("Лента заказов")
@allure.feature("Счётчик заказов")
@allure.title("Счётчик 'Выполнено за сегодня' увеличивается после нового заказа")
def test_total_orders_counter_today_increases(driver, login_by_api):
    feed_page = FeedPage(driver)
    feed_page.open()
    before_count = feed_page.get_total_orders_count_today()

    main_page = MainPage(driver)
    main_page.open()
    main_page.drag_ingredient_to_constructor()
    main_page.click_make_order()

    feed_page.open()
    after_count = feed_page.get_total_orders_count_today()

    assert before_count < after_count

@allure.epic("Лента заказов")
@allure.feature("Раздел 'В работе'")
@allure.title("После оформления заказа он появляется в разделе 'В работе'")
def test_order_appears_in_progress_section(driver, login_by_api):
    main_page = MainPage(driver)
    main_page.open()
    main_page.open()
    main_page.drag_ingredient_to_constructor()
    main_page.click_make_order()
    
    order_number = main_page.get_order_confirmation_number()

    feed = FeedPage(driver)
    feed.open()
    in_progress_number = feed.get_order_in_progress_number()
    
    assert order_number == in_progress_number
    