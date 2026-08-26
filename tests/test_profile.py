from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import TEST_EMAIL, TEST_PASSWORD
from locators import (
    EMAIL_INPUT,
    PASSWORD_INPUT,
    LOGIN_BUTTON,
    PERSONAL_ACCOUNT_BUTTON,
    PROFILE_LINK,
    CONSTRUCTOR_LINK,
    LOGO,
    LOGOUT_BUTTON
)
from urls import BASE_URL, LOGIN_URL


def login(driver):
    driver.get(LOGIN_URL)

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
        EC.visibility_of_element_located(PERSONAL_ACCOUNT_BUTTON)
    )


class TestProfile:

    def test_go_to_personal_account(self, driver):
        login(driver)

        driver.find_element(
            *PERSONAL_ACCOUNT_BUTTON
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PROFILE_LINK)
        )

        assert "/account/profile" in driver.current_url

    def test_go_to_constructor_from_personal_account(self, driver):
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
            EC.url_to_be(BASE_URL)
        )

        assert driver.current_url == BASE_URL

    def test_go_to_constructor_by_logo(self, driver):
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
            EC.url_to_be(BASE_URL)
        )

        assert driver.current_url == BASE_URL

    def test_logout(self, driver):
        login(driver)

        WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)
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