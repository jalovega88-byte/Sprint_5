from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from generators import generate_email, generate_password
from locators import (
    NAME_INPUT,
    EMAIL_INPUT,
    PASSWORD_INPUT,
    REGISTER_BUTTON,
    INVALID_PASSWORD_ERROR
)
from urls import REGISTER_URL


class TestRegistration:

    def test_successful_registration(self, driver):
        driver.get(REGISTER_URL)

        name = "Тест Тестов"
        email = generate_email()
        password = generate_password()

        driver.find_element(*NAME_INPUT).send_keys(name)
        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)

        driver.find_element(*REGISTER_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.invisibility_of_element_located(REGISTER_BUTTON)
        )

    def test_registration_with_invalid_password(self, driver):
        driver.get(REGISTER_URL)

        name = "Тест Тестов"
        email = generate_email()
        password = "12345"

        driver.find_element(*NAME_INPUT).send_keys(name)
        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)

        driver.find_element(*REGISTER_BUTTON).click()

        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(INVALID_PASSWORD_ERROR)
        )

        assert error.is_displayed()