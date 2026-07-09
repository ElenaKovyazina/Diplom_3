import pytest
import allure
from selenium import webdriver
from data import URL
from helpers import Person
from locators import AuthLoginLocators
from pages.register_page import RegisterPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):

    browser_instance = None
    
    if request.param == "chrome":
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--window-size=1920,1080")
        browser_instance = webdriver.Chrome(options=chrome_options)
        
    elif request.param == "firefox":
        firefox_options = webdriver.FirefoxOptions()
        browser_instance = webdriver.Firefox(options=firefox_options)


    browser_instance.get(URL.CONSTRUCTOR_PAGE)
    
    yield browser_instance
    browser_instance.quit()


@pytest.fixture
def create_user(driver):
    data = Person.create_data_correct_user()
    
    with allure.step("Регистрация нового уникального пользователя"):

        driver.get(URL.REG_PAGE)


        time.sleep(1)
        
        register_page = RegisterPage(driver)

        register_page.register_new_user(
            name=data["name"], 
            email=data["email"], 
            password=data["password"]
        )


        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(AuthLoginLocators.EMAIL_FIELD),
            message="Страница авторизации /login не загрузилась после регистрации"
        )
       
    yield data
