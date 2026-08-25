def test_open_stellar_burgers(driver):
    driver.get("https://stellarburgers.education-services.ru/")

    assert (
        driver.current_url
        == "https://stellarburgers.education-services.ru/"
    )