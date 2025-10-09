import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from urls import BASE_URL, LOGIN_API_URL
from test_data import VALID_EMAIL, VALID_PASSWORD
import requests

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)
        options = driver.maximize_window()
    elif browser == "firefox":
        options = FirefoxOptions()
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Firefox(options=options)
        options = driver.maximize_window()
    
    yield driver
    driver.quit()

@pytest.fixture
def login_by_api(driver):
    body = {
        "email": VALID_EMAIL,
        "password": VALID_PASSWORD
    }

    response = requests.post(
        url= LOGIN_API_URL,
        json=body
    )

    access_token = response.json()["accessToken"]
    refresh_token = response.json()["refreshToken"]
    
    driver.get(BASE_URL)
    driver.execute_script(
        "window.localStorage.setItem('accessToken', arguments[0]);",
        access_token
    )
    driver.execute_script(
        "window.localStorage.setItem('refreshToken', arguments[0]);",
        refresh_token
    )

    driver.refresh()  
    return driver
