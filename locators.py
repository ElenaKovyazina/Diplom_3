from selenium.webdriver.common.by import By


class HeaderLocators:

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[contains(text(), 'Конструктор')]")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[contains(text(), 'Лента Заказов')]")


class RegisterPageLocators:

    NAME_FIELD = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
    REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Зарегистрироваться')]")
    


class AuthLoginLocators:

    EMAIL_FIELD = (By.XPATH, "//input[@name='name']")
    PASSWORD_FIELD = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON_ANY_FORMS = (By.XPATH, "//button[contains(text(), 'Войти')]")
    LOGIN_TEXT = (By.XPATH, "//h2[contains(text(), 'Вход')]")

    

class MainPageLocators:

    LOGIN_PROFILE_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")
    PROFILE_BUTTON = (By.XPATH, "//p[contains(text(), 'Личный Кабинет')]")
    MAIN_LIST_TITLE = (By.XPATH, "//h1[(text()='Соберите бургер')]")


    INGREDIENT_CARD = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']/ancestor::a")
    FILLING_MEAT_CARD = (By.XPATH, "//p[text()='Говяжий метеорит (отбивная)']/ancestor::a")
    FILLING_SAUCE_CARD = (By.XPATH, "//p[text()='Соус фирменный Space Sauce']/ancestor::a")
  
    MODAL_WINDOW = (By.XPATH, "//*[contains(@class, 'modal_opened')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'close')]")
    
    BUN_COUNTER = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']/ancestor::a//*[contains(@class, 'counter')]")
    MEAT_COUNTER = (By.XPATH, "//p[text()='Говяжий метеорит (отбивная)']/ancestor::a//*[contains(@class, 'counter')]")
    SAUCE_COUNTER = (By.XPATH, "//p[text()='Соус фирменный Space Sauce']/ancestor::a//*[contains(@class, 'counter')]")

    BUN_DROP_ZONE = (By.XPATH, "//*[contains(@class, 'BurgerConstructor_basket')]")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
    ORDER_NUMBER_MODAL = (By.XPATH, "//*[contains(@class, 'Modal_modal__title_id')] | //*[contains(@class, 'Modal_modal__title')]")


class FeedLocators:
     
    ALL_TIME_COUNTER = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']/following-sibling::p[contains(@class,'OrderFeed_number')]",
    )
    TODAY_COUNTER = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p[contains(@class,'OrderFeed_number')]",
    )
    IN_PROGRESS_LIST = (By.CSS_SELECTOR, "ul[class*='OrderFeed_orderListReady'] li")