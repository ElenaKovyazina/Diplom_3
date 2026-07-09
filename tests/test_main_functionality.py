import allure
import pytest


from data import URL
from pages.main_page import MainPage
from locators import MainPageLocators

class TestMainFunctionality:

    @allure.title('Переход по клику на «Конструктор»')
    def test_navigate_to_constructor(self, driver):
        driver.get(URL.ORDER_FEED_PAGE)
        main_page = MainPage(driver)
        main_page.click_constructor_button()
        assert driver.current_url == URL.CONSTRUCTOR_PAGE

    @allure.title('Переход по клику на раздел «Лента заказов»')
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.click_order_feed_button()
        assert "/feed" in driver.current_url

    @allure.title('Если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_ingredient_modal_opens(self, driver):
        main_page = MainPage(driver)
        main_page.click_on_ingredient()

        assert main_page.ingredient_modal_is_displayed()

    @allure.title('Всплывающее окно закрывается кликом по крестику')
    def test_ingredient_modal_closes(self, driver):
        main_page = MainPage(driver)
        main_page.click_on_ingredient()
        main_page.click_close_modal_button()

        assert main_page.wait_for_modal_to_disappear()

    @allure.title('При добавлении ингредиентов в заказ счётчик этих ингредиентов увеличивается')
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        
        initial_bun = main_page.get_ingredient_counter_value(MainPageLocators.BUN_COUNTER)
        initial_meat = main_page.get_ingredient_counter_value(MainPageLocators.MEAT_COUNTER)
        initial_sauce = main_page.get_ingredient_counter_value(MainPageLocators.SAUCE_COUNTER)
                
        main_page.drag_and_drop_ingredient_to_constructor()

        new_bun = main_page.get_ingredient_counter_value(MainPageLocators.BUN_COUNTER)
        new_meat = main_page.get_ingredient_counter_value(MainPageLocators.MEAT_COUNTER)
        new_sauce = main_page.get_ingredient_counter_value(MainPageLocators.SAUCE_COUNTER)

        assert new_bun > initial_bun, f"Счётчик булки не увеличился. Было: {initial_bun}, стало: {new_bun}"
        assert new_meat > initial_meat, f"Счётчик мяса не увеличился. Было: {initial_meat}, стало: {new_meat}"
        assert new_sauce > initial_sauce, f"Счётчик соуса не увеличился. Было: {initial_sauce}, стало: {new_sauce}"        
        
