import allure
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from urls import FORGOT_PASSWORD_URL, RESET_PASSWORD_URL
from test_data import VALID_EMAIL

@allure.epic("Восстановление пароля")
@allure.feature("Переход на страницу восстановления")
@allure.title("Переход по ссылке 'Восстановить пароль' со страницы логина")
def test_navigate_to_forgot_password_page(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.click_forgot_password_link()
    
    assert driver.current_url == FORGOT_PASSWORD_URL


@allure.epic("Восстановление пароля")
@allure.feature("Форма восстановления")
@allure.title("Ввод email и нажатие на кнопку 'Восстановить'")
def test_restore_password_form_submission(driver):
    forgot_password_page = ForgotPasswordPage(driver)
    forgot_password_page.open()
    forgot_password_page.enter_email(VALID_EMAIL)
    forgot_password_page.click_restore_button()

    assert driver.current_url == RESET_PASSWORD_URL

@allure.epic("Восстановление пароля")
@allure.feature("Активное состояние поля")
@allure.title("Клик по иконке 'показать/скрыть пароль' активирует поле")
def test_password_field_activation(driver):
    forgot_password_page = ForgotPasswordPage(driver)
    forgot_password_page.open()
    forgot_password_page.click_restore_button()   
    reset_password_page = ResetPasswordPage(driver)
    reset_password_page.click_toggle_password_visibility()

    assert reset_password_page.is_password_field_highlighted()