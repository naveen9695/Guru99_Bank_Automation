import pytest
from selenium import webdriver
from utilities.config_reader import ConfigReader


@pytest.fixture
def driver():

    browser = ConfigReader.get_browser().lower()

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "edge":
        driver = webdriver.Edge()

    else:
        raise ValueError("Unsupported browser")

    try:
        driver.maximize_window()
        yield driver
    finally:
        driver.quit()