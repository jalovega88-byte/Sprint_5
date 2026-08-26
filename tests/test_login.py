from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import TEST_EMAIL, TEST_PASSWORD
from locators import (
    LOGIN_FROM_MAIN_BUTTON,
    PERSONAL_ACCOUNT_BUTTON,
    LOGIN_FROM_REGISTER_LINK,
    FORGOT_PASSWORD_LINK,
    LOGIN_FROM_FORGOT_PASSWORD_LINK,
    EMAIL_INPUT,
    PASSWORD_INPUT,
    LOGIN_BUTTON
)
from urls import BASE_URL, LOGIN_URL, REGISTER_URL


def login(driver):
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
        EC.url_to_be(BASE_URL)
    )


class TestLogin:

    def test_login_from_main(self, driver):
        driver.get(BASE_URL)

        driver.find_element(
            *LOGIN_FROM_MAIN_BUTTON
        ).click()

        login(driver)

        assert driver.current_url == BASE_URL

    def test_login_from_personal_account(self, driver):
        driver.get(BASE_URL)

        driver.find_element(
            *PERSONAL_ACCOUNT_BUTTON
        ).click()

        login(driver)

        assert driver.current_url == BASE_URL

    def test_login_from_register(self, driver):
        driver.get(REGISTER_URL)

        driver.find_element(
            *LOGIN_FROM_REGISTER_LINK
        ).click()

        login(driver)

        assert driver.current_url == BASE_URL

    def test_login_from_forgot_password(self, driver):
        driver.get(LOGIN_URL)

        driver.find_element(
            *FORGOT_PASSWORD_LINK
        ).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/forgot-password")
        )

        driver.find_element(
            *LOGIN_FROM_FORGOT_PASSWORD_LINK
        ).click()

        login(driver)

        assert driver.current_url == BASE_URL