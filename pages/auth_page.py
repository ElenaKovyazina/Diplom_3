import allure
from pages.base_page import BasePage
from locators import AuthLoginLocators, MainPageLocators
from selenium.webdriver.support import expected_conditions as EC


class AuthUserPage(BasePage):

    @allure.step('Переход на страницу авторизации по кнопке "Войти в аккаунт"')
    def click_personal_account_button(self):
        self.click_on_element(MainPageLocators.LOGIN_PROFILE_BUTTON)

    @allure.step('Заполнить поле "Email"')
    def set_email_field(self, user_email):
        self.set_text_to_element(AuthLoginLocators.EMAIL_FIELD, user_email)

    @allure.step('Заполнить поле "Пароль"')
    def set_password_field(self, user_password):
        self.set_text_to_element(AuthLoginLocators.PASSWORD_FIELD, user_password)


    @allure.step('Нажать на кнопку «Войти»')
    def click_login_button(self):
        self.click_on_element(AuthLoginLocators.LOGIN_BUTTON_ANY_FORMS)

    @allure.step('Авторизация пользователя {user_email}')
    def login(self, user_email, user_password):
        
        self.wait_for_element_to_be_clickable(AuthLoginLocators.EMAIL_FIELD)
        self.set_email_field(user_email)
        self.set_password_field(user_password)
        self.click_login_button()

        self.wait.until(EC.url_changes(self.get_current_url()))

    @allure.step('Проверка отображения текста "Вход" на странице авторизации')
    def is_login_text_visible(self):
        return self.element_is_visible(AuthLoginLocators.LOGIN_TEXT)
