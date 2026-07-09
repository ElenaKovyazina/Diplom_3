import allure
import pytest
import time

from data import URL
from pages.main_page import MainPage
from pages.auth_page import AuthUserPage
from pages.feed_page import FeedPage


class TestOrderFeed:

    @allure.title('Проверка счётчиков Ленты и раздела "В работе" при создании заказа')
    def test_counters_and_order_status_in_feed(self, driver, create_user):
        user_data = create_user 
        
        with allure.step("Открыть 'Ленту заказов' гостем и зафиксировать начальные значения счётчиков"):
            driver.get(URL.ORDER_FEED_PAGE)
            feed_page = FeedPage(driver)

            time.sleep(2.5)
            
            initial_all_time = feed_page.get_all_time_orders_count()
            initial_today = feed_page.get_today_orders_count()
        
        with allure.step("Перейти на страницу входа и авторизоваться созданным пользователем"):
            driver.get(URL.LOG_PAGE)
            auth_page = AuthUserPage(driver)
            time.sleep(2.5)
            auth_page.login(user_data["email"], user_data["password"])
        
        with allure.step("Собрать бургер и нажать 'Оформить заказ'"):
            main_page = MainPage(driver)
            main_page.drag_and_drop_ingredient_to_constructor()
            time.sleep(1.5)
            main_page.click_create_order_button()
        
        with allure.step("Получить номер заказа и закрыть модальное окно"):
            order_number = main_page.get_created_order_id()
            main_page.click_close_modal_button()
        
        with allure.step("Вернуться в 'Ленту заказов' для выполнения проверок"):
            main_page.click_order_feed_button()
            time.sleep(3)
            feed_page = FeedPage(driver)

        with allure.step("Проверить, что счётчик 'Выполнено за всё время' увеличился на +1"):
            assert feed_page.get_all_time_orders_count() == initial_all_time + 1
        
        with allure.step("Проверить, что счётчик 'Выполнено за сегодня' увеличился на +1"):
            assert feed_page.get_today_orders_count() == initial_today + 1
        
        with allure.step("Проверить, что номер созданного заказа отображается в разделе 'В работе'"):
            feed_page.wait_order_in_progress(order_number)
