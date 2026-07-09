import allure
import time
from selenium.webdriver import ActionChains
from pages.base_page import BasePage
from locators import HeaderLocators, MainPageLocators
from selenium.webdriver.support import expected_conditions as EC


class MainPage(BasePage):

    @allure.step('Кликнуть по кнопке "Конструктор" в хедере')
    def click_constructor_button(self):
        element = self.wait_until_element_visibility(HeaderLocators.CONSTRUCTOR_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Кликнуть по кнопке "Лента Заказов" в хедере')
    def click_order_feed_button(self):
        element = self.wait_until_element_visibility(HeaderLocators.ORDER_FEED_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Кликнуть на карточку первого доступного ингредиента')
    def click_on_ingredient(self):

        element = self.wait_until_element_visibility(MainPageLocators.INGREDIENT_CARD)
        self.driver.execute_script("arguments[0].click();", element)


    @allure.step('Кликнуть на кнопку-крестик для закрытия модального окна')
    def click_close_modal_button(self):
        element = self.wait_until_element_visibility(MainPageLocators.MODAL_CLOSE_BUTTON)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()

    @allure.step('Проверить отображение всплывающего окна')
    def ingredient_modal_is_displayed(self):
        return self.element_is_visible(MainPageLocators.MODAL_WINDOW)

    @allure.step('Дождаться полного закрытия и исчезновения модального окна деталей')
    def wait_for_modal_to_disappear(self):
        time.sleep(1)
        try:
            return not self.driver.find_element(*MainPageLocators.MODAL_WINDOW).is_displayed()
        except:
            return True
    
    @allure.step('Получить текущее числовое значение счетчика ингредиента')
    def get_ingredient_counter_value(self, locator):
        try:
            counter_text = self.driver.find_element(*locator).text.strip()
            if counter_text == "":
                return 0
            return int(counter_text)
        except:
            return 0 

    @allure.step('Создаем бургер и перетаскиваем в зону сборки заказа (Drag-and-Drop)')
    def drag_and_drop_ingredient_to_constructor(self):
        
        bun = self.wait_until_element_visibility(MainPageLocators.INGREDIENT_CARD)
        meat = self.wait_until_element_visibility(MainPageLocators.FILLING_MEAT_CARD)
        sauce = self.wait_until_element_visibility(MainPageLocators.FILLING_SAUCE_CARD)
        target_zone = self.wait_until_element_visibility(MainPageLocators.BUN_DROP_ZONE)
        
     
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
        
        self.driver.execute_script(html5_drag_drop_script, bun, target_zone)
        self.driver.execute_script(html5_drag_drop_script, meat, target_zone)
        self.driver.execute_script(html5_drag_drop_script, sauce, target_zone)
        
        time.sleep(1.5)


        
    @allure.step('Кликнуть по кнопке "Оформить заказ"')
    def click_create_order_button(self):
        self.click_on_element(MainPageLocators.CREATE_ORDER_BUTTON)
  
        
    @allure.step('Получить уникальный номер созданного заказа из всплывающего окна')
    def get_created_order_id(self):
        self.wait.until_not(EC.text_to_be_present_in_element(MainPageLocators.ORDER_NUMBER_MODAL, "9999"))
        return self.get_text_from_element(MainPageLocators.ORDER_NUMBER_MODAL)

   