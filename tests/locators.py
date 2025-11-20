from selenium.webdriver.common.by import By

class Locators:
    
    ACCOUNT_LOGIN = (By.XPATH, "//button[text() = 'Войти в аккаунт']") #Кнопка Войти в аккаунт
    #Регистрация
    REGISTRATION_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']") #Кнопка-ссылка на Зарегистрироваться
    REG_NAME_INPUT = (By.XPATH, "//label[text()='Имя']/parent::div//input[@class='text input__textfield text_type_main-default']") #Поле ввода Имя
    REG_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/parent::div//input[@class='text input__textfield text_type_main-default']") #Поле ввода Email   
    REG_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/parent::div//input[@class='text input__textfield text_type_main-default']") #Поле ввода Пароль   
    REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']") #Кнопка Зарегистрироваться(после ввода данных)
    PASSWORD_ERORR_TEXT = (By.XPATH, "//p[text()='Некорректный пароль']") #Текст ошибки под полем Пароль
    BUTTON_LOGIN_IN_REGISTRATION = (By.XPATH, "//p[contains(@class, 'text_type_main-default')]//a[@href='/login']") #Кнопка Войти под формой Регистрация

    #Вход
    LOGIN_HEADER = (By.XPATH, "//h2[text()='Вход']") #Заголовок Вход
    LOGIN_BUTTON_MAIN =(By.XPATH, "//button[text() = 'Войти']") #Кнопка Войти     
    LOGIN_EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/parent::div//input[@class='text input__textfield text_type_main-default']") #Поле ввода Email   
    LOGIN_PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/parent::div//input[@class='text input__textfield text_type_main-default']")   #Поле ввода Пароль 
    ORDER_BUTTON =  (By.XPATH, "//button[text()='Оформить заказ']") 

    PASSWORD_RECOVERY_BUTTON = (By.XPATH,"//a[@href='/forgot-password']") #Кнопка Восстановить пароль
    LOGIN_BUTTON_PASS_REC = (By.XPATH, "//a[@href='/login']") #Кнопка войти под вормой Восстановления пароля

    #Личный кабинет
    PROFILE_BUTTON = (By.XPATH, "//nav//a[@href='/account']//p/..")  #Кнопка Личный кабинет 
    PROFILE_LINK = (By.XPATH, "//a[@href='/account/profile']") #Кнопка Профиль 
    
    
    CONSTRUCTION_LINK = (By.XPATH, "//p[text()='Конструктор']") #Кнопка -ссылка Конструктор

    LOGO_STELLAR_BURGERS = (By.XPATH, "//a[@href='/']") #Логотип Stellar Burgers
  
    EXIT_BUTTON = (By.XPATH, "//button[text() = 'Выход']") #Кнопка Выход в личном кабинете

    SAUCE_BUTTON = (By.XPATH, "//span[text()='Соусы']") #Кнопка Соусы
    SAUCE_HEADER = (By.XPATH, "//h2[text()='Соусы']") #Заголовоек раздела Соусы
    BUN_BUTTON = (By.XPATH, "//span[text()='Булки']") #Кнопка Булки
    BUN_HEADER = (By.XPATH, "//h2[text()='Булки']") #Заголовоек раздела Булки
    FILLING_BUTTON = (By.XPATH, "//span[text()='Начинки']") #Кнопка Начинки
    FILLING_HEADER = (By.XPATH, "//h2[text()='Начинки']") #Заголовоек раздела Начинки    