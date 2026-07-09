import allure
from pages.base_page import BasePage
from locators import RegisterPageLocators


class RegisterPage(BasePage):

    @allure.step('Заполнить поле "Имя" на странице регистрации')
    def set_name(self, name):
        self.set_text_to_element(RegisterPageLocators.NAME_FIELD, name)

    @allure.step('Заполнить поле "Email" на странице регистрации')
    def set_email(self, email):
        self.set_text_to_element(RegisterPageLocators.EMAIL_FIELD, email)

    @allure.step('Заполнить поле "Пароль" на странице регистрации')
    def set_password(self, password):
        self.set_text_to_element(RegisterPageLocators.PASSWORD_FIELD, password)

    @allure.step('Нажать на кнопку "Зарегистрироваться"')
    def click_register_button(self):
        
        element = self.wait_until_element_visibility(RegisterPageLocators.REGISTER_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)
      
    @allure.step('Регистрация нового пользователя')
    def register_new_user(self, name, email, password):
        self.set_name(name)
        self.set_email(email)
        self.set_password(password)
        self.click_register_button()
