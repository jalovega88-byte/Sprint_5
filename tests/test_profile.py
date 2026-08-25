from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    LOGIN_FROM_MAIN_BUTTON,
    EMAIL_INPUT,
    PASSWORD_INPUT,
    LOGIN_BUTTON,
    PERSONAL_ACCOUNT_BUTTON,
    PROFILE_LINK,
    CONSTRUCTOR_LINK,
    LOGO,
    LOGOUT_BUTTON
)


TEST_EMAIL = "ekaterina_ialovega_50_111@yandex.ru"
TEST_PASSWORD = "123456qwe"


def login(driver):
    driver.get(
        "https://stellarburgers.education-services.ru/login"
    )

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(EMAIL_INPUT)
    )

    driver.find_element(
        *EMAIL_INPUT
    ).send_keys(TEST_EMAIL)

    driver.find_element(
        *PASSWORD_INPUT
    ).send_keys(TEST_PASSWORD)

    driver.find_element(
        *LOGIN_BUTTON
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_to_be(
            "https://stellarburgers.education-services.ru/"
        )
    )


def test_go_to_personal_account(driver):
    login(driver)

    driver.find_element(
        *PERSONAL_ACCOUNT_BUTTON
    ).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(PROFILE_LINK)
    )

    assert "/account/profile" in driver.current_url


def test_go_to_constructor_from_personal_account(driver):
    login(driver)

    driver.find_element(
        *PERSONAL_ACCOUNT_BUTTON
    ).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(PROFILE_LINK)
    )

    driver.find_element(
        *CONSTRUCTOR_LINK
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_to_be(
            "https://stellarburgers.education-services.ru/"
        )
    )

    assert driver.current_url == (
        "https://stellarburgers.education-services.ru/"
    )


def test_go_to_constructor_by_logo(driver):
    login(driver)

    driver.find_element(
        *PERSONAL_ACCOUNT_BUTTON
    ).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(PROFILE_LINK)
    )

    driver.find_element(
        *LOGO
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_to_be(
            "https://stellarburgers.education-services.ru/"
        )
    )

    assert driver.current_url == (
        "https://stellarburgers.education-services.ru/"
    )


def test_logout(driver):
    login(driver)

    driver.find_element(
        *PERSONAL_ACCOUNT_BUTTON
    ).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(PROFILE_LINK)
    )

    driver.find_element(
        *LOGOUT_BUTTON
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

    assert "/login" in driver.current_url