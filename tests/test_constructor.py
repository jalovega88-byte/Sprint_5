from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    BUNS_SECTION,
    SAUCES_SECTION,
    FILLINGS_SECTION
)


def test_go_to_buns(driver):
    driver.get(
        "https://stellarburgers.education-services.ru/"
    )

    element = driver.find_element(
        *BUNS_SECTION
    )

    driver.execute_script(
        "arguments[0].scrollIntoView();",
        element
    )

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            BUNS_SECTION
        )
    )

    assert element.is_displayed()


def test_go_to_sauces(driver):
    driver.get(
        "https://stellarburgers.education-services.ru/"
    )

    element = driver.find_element(
        *SAUCES_SECTION
    )

    driver.execute_script(
        "arguments[0].scrollIntoView();",
        element
    )

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            SAUCES_SECTION
        )
    )

    assert element.is_displayed()


def test_go_to_fillings(driver):
    driver.get(
        "https://stellarburgers.education-services.ru/"
    )

    element = driver.find_element(
        *FILLINGS_SECTION
    )

    driver.execute_script(
        "arguments[0].scrollIntoView();",
        element
    )

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            FILLINGS_SECTION
        )
    )

    assert element.is_displayed()