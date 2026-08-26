from urls import BASE_URL


class TestBrowser:

    def test_open_stellar_burgers(self, driver):
        driver.get(BASE_URL)

        assert driver.current_url == BASE_URL