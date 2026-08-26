from selenium.webdriver.common.by import By

# ===== Шапка =====

LOGO = (
    By.CSS_SELECTOR,
    'a[href="/"]'
)  # Логотип Stellar Burgers

# ===== Регистрация =====

NAME_INPUT = (
    By.XPATH,
    "//label[text()='Имя']/following-sibling::input"
)  # Поле «Имя»

EMAIL_INPUT = (
    By.XPATH,
    "//label[text()='Email']/following-sibling::input"
)  # Поле «Email»

PASSWORD_INPUT = (
    By.XPATH,
    "//label[text()='Пароль']/following-sibling::input"
)  # Поле «Пароль»

REGISTER_BUTTON = (
    By.XPATH,
    "//button[text()='Зарегистрироваться']"
)  # Кнопка «Зарегистрироваться»

INVALID_PASSWORD_ERROR = (
    By.XPATH,
    "//p[text()='Некорректный пароль']"
)  # Ошибка «Некорректный пароль»


# ===== Вход =====

LOGIN_BUTTON = (
    By.XPATH,
    "//button[text()='Войти']"
)  # Кнопка «Войти»

LOGIN_FROM_MAIN_BUTTON = (
    By.XPATH,
    "//button[text()='Войти в аккаунт']"
)  # Кнопка «Войти в аккаунт»

LOGIN_FROM_REGISTER_LINK = (
    By.XPATH,
    "//a[text()='Войти']"
)  # Ссылка «Войти» в форме регистрации

FORGOT_PASSWORD_LINK = (
    By.XPATH,
    "//a[text()='Восстановить пароль']"
)  # Ссылка «Восстановить пароль»

LOGIN_FROM_FORGOT_PASSWORD_LINK = (
    By.XPATH,
    "//a[text()='Войти']"
)


# ===== Личный кабинет =====

PERSONAL_ACCOUNT_BUTTON = (
    By.XPATH,
    "//p[text()='Личный Кабинет']"
)  # Ссылка «Личный Кабинет»

PROFILE_LINK = (
    By.XPATH,
    "//a[text()='Профиль']"
)  # Раздел «Профиль»

LOGOUT_BUTTON = (
    By.XPATH,
    "//button[text()='Выход']"
)  # Кнопка «Выход»


# ===== Конструктор =====

CONSTRUCTOR_LINK = (
    By.XPATH,
    "//p[text()='Конструктор']"
)  # Ссылка «Конструктор»

BUNS_SECTION = (
    By.XPATH,
    "//h2[text()='Булки']"
)  # Раздел «Булки»

SAUCES_SECTION = (
    By.XPATH,
    "//h2[text()='Соусы']"
)  # Раздел «Соусы»

FILLINGS_SECTION = (
    By.XPATH,
    "//h2[text()='Начинки']"
)  # Раздел «Начинки»
