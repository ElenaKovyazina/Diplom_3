import allure
from pages.base_page import BasePage
from locators import FeedLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException


class FeedPage(BasePage):

    @allure.step('Получение числового значения счётчика "Выполнено за всё время"')
    def get_all_time_orders_count(self):
        element = self.wait_until_element_visibility(FeedLocators.ALL_TIME_COUNTER)
        self.wait_until_text_is_digit(FeedLocators.ALL_TIME_COUNTER)
        count_text = element.text.strip()
        return int(count_text)

    @allure.step('Получение числового значения счётчика "Выполнено за сегодня"')
    def get_today_orders_count(self):
        element = self.wait_until_element_visibility(FeedLocators.TODAY_COUNTER)
        self.wait_until_text_is_digit(FeedLocators.TODAY_COUNTER)
        count_text = element.text.strip()
        return int(count_text)

    @allure.step('Получение списка всех номеров заказов, находящихся в разделе "В работе"')
    def get_orders_in_progress_list(self):
        self.wait.until(EC.presence_of_all_elements_located(FeedLocators.IN_PROGRESS_LIST))
        elements = self.find_all_elements(FeedLocators.IN_PROGRESS_LIST)
        return [el.text for el in elements]

    @allure.step("Дождаться появления заказа {order_number} в разделе 'В работе' через WebDriverWait")
    def wait_order_in_progress(self, order_number):
        wait = WebDriverWait(self.driver, timeout=30, ignored_exceptions=[StaleElementReferenceException])
        return wait.until(
            lambda d: any(order_number in el.text.strip() for el in d.find_elements(*FeedLocators.IN_PROGRESS_LIST)),
            message=f"Заказ {order_number} так и не появился на доске 'В работе' за 30 секунд"
        )
