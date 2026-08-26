import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    yield driver

    driver.quit()