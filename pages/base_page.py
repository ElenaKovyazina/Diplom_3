import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step('Поиск элемента {locator}')
    def find_element(self, locator):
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

    @allure.step('Кликнуть на элемент через JavaScript')
    def click_js(self, locator):
        element = self.wait_until_element_visibility(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Выполнить HTML5 Drag-and-Drop перетаскивание через JavaScript')
    def drag_and_drop_via_js(self, source_locator, target_locator):

        source_element = self.wait_until_element_visibility(source_locator)
        target_element = self.wait_until_element_visibility(target_locator)

        html5_drag_drop_script = """
        var src = arguments[0], tg = arguments[1];
        var dataTransfer = new DataTransfer();
        function emit(target, type) {
            var ev = new DragEvent(type, { bubbles: true, cancelable: true, dataTransfer: dataTransfer });
            target.dispatchEvent(ev);
        }
        emit(src, 'dragstart');
        emit(tg, 'dragenter');
        emit(tg, 'dragover');
        emit(tg, 'drop');
        emit(src, 'dragend');
        """
        self.driver.execute_script(html5_drag_drop_script, source_element, target_element)

    @allure.step('Получить видимость элемента без ожидания')
    def is_element_displayed_now(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except:
            return False

    @allure.step('Получить текст элемента без ожидания')
    def get_element_text_now(self, locator):
        try:
            return self.driver.find_element(*locator).text.strip()
        except:
            return ""
        

    @allure.step('Найти список всех элементов по локатору {locator}')
    def find_all_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step('Дождаться выполнения условия')
    def wait_until_condition(self, method, timeout=30, message=""):
        return WebDriverWait(self.driver, timeout).until(method, message)

    @allure.step('Открыть страницу по URL-адресу: {url}')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Дождаться исчезновения элемента {locator} с экрана')
    def wait_until_element_invisibility(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step('Дождаться, пока текст в элементе {locator} станет числовым значением')
    def wait_until_text_is_digit(self, locator):
        return self.wait.until(lambda d: d.find_element(*locator).text.strip().isdigit())

    
