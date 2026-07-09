import allure
import time
from selenium.webdriver import ActionChains
from pages.base_page import BasePage
from locators import HeaderLocators, MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators


    @allure.step('Кликнуть по кнопке "Конструктор" в хедере')
    def click_constructor_button(self):
        self.click_js(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Кликнуть по кнопке "Лента Заказов" в хедере')
    def click_order_feed_button(self):
        self.click_js(HeaderLocators.ORDER_FEED_BUTTON)

    @allure.step('Кликнуть на карточку первого доступного ингредиента')
    def click_on_ingredient(self):
        self.click_js(MainPageLocators.INGREDIENT_CARD)

    @allure.step('Кликнуть на кнопку-крестик для закрытия модального окна')
    def click_close_modal_button(self):
        self.click_js(MainPageLocators.MODAL_CLOSE_BUTTON)  

    @allure.step('Проверить отображение всплывающего окна')
    def ingredient_modal_is_displayed(self):
        return self.element_is_visible(MainPageLocators.MODAL_WINDOW)

    @allure.step('Дождаться полного закрытия и исчезновения модального окна деталей')
    def wait_for_modal_to_disappear(self):
        self.wait_until_element_invisibility(MainPageLocators.MODAL_WINDOW)
        return not self.is_element_displayed_now(MainPageLocators.MODAL_WINDOW)
    
    @allure.step('Получить текущее числовое значение счетчика ингредиента')
    def get_ingredient_counter_value(self, locator):
        counter_text = self.get_element_text_now(locator)
        if counter_text == "":
            return 0
        return int(counter_text)

    @allure.step('Создаем бургер и перетаскиваем в зону сборки заказа (Drag-and-Drop)')
    def drag_and_drop_ingredient_to_constructor(self):

        self.drag_and_drop_via_js(MainPageLocators.INGREDIENT_CARD, MainPageLocators.BUN_DROP_ZONE)
        self.drag_and_drop_via_js(MainPageLocators.FILLING_MEAT_CARD, MainPageLocators.BUN_DROP_ZONE)
        self.drag_and_drop_via_js(MainPageLocators.FILLING_SAUCE_CARD, MainPageLocators.BUN_DROP_ZONE)
        
        self.wait_until_text_is_digit(MainPageLocators.BUN_COUNTER)
        
    @allure.step('Кликнуть по кнопке "Оформить заказ"')
    def click_create_order_button(self):
        self.click_on_element(MainPageLocators.CREATE_ORDER_BUTTON)
        
    @allure.step('Получить уникальный номер созданного заказа из всплывающего окна')
    def get_created_order_id(self):
        self.wait_until_element_visibility(MainPageLocators.ORDER_NUMBER_MODAL)
        WebDriverWait(self.driver, 15).until_not(
            EC.text_to_be_present_in_element(MainPageLocators.ORDER_NUMBER_MODAL, "9999"),
            message="Бэкенд Stellar Burgers не успел сгенерировать реальный номер заказа, на экране остались девятки"
        )
        
        return self.get_text_from_element(MainPageLocators.ORDER_NUMBER_MODAL)