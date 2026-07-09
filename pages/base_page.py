import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        # Задаем базовое явное ожидание в 10 секунд
        self.wait = WebDriverWait(driver, 10)

    @allure.step('Поиск элемента {locator}')
    def find_element(self, locator):
        # ИСПРАВЛЕНО: Заменено на корректное имя метода Selenium
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step('Ожидание кликабельности элемента {locator}')
    def wait_for_element_to_be_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step('Ожидание видимости элемента {locator}')
    def wait_until_element_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Кликнуть на элемент {locator}')
    def click_on_element(self, locator):
        self.wait_for_element_to_be_clickable(locator).click()

    @allure.step('Ввести текст в элемент {locator}')
    def set_text_to_element(self, locator, text):
        self.wait_until_element_visibility(locator).send_keys(text)

    @allure.step('Получить текст из элемента {locator}')
    def get_text_from_element(self, locator):
        return self.wait_until_element_visibility(locator).text

    @allure.step('Проверить видимость элемента {locator}')
    def element_is_visible(self, locator):
        try:
            return self.wait_until_element_visibility(locator).is_displayed()
        except:
            return False

    @allure.step('Получить текущий URL адрес из браузера')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Скролл к элементу {locator} и клик')
    def scroll_to_element_and_click(self, locator):
        element = self.wait_until_element_visibility(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self.driver.execute_script("arguments[0].click();", element)

