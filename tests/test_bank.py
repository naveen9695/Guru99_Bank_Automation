import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage
from utilities.config_reader import ConfigReader
from utilities.excel_reader import ExcelReader


@pytest.fixture
def logged_in_page(driver):
    login = LoginPage(driver)
    login.open_page()

    user_id, password = ExcelReader.get_credentials()

    login.enter_user_id(user_id)
    login.enter_password(password)

    assert login.get_entered_user_id() == user_id
    assert login.get_entered_password() == password, \
        "Password was not populated correctly"

    login.click_login()

    home = HomePage(driver)

    assert home.is_login_successful()

    return home


def test_tc01_login_page_title(driver):
    login = LoginPage(driver)
    login.open_page()

    assert login.get_title() == ConfigReader.get_login_title()


def test_tc02_login_page_elements(driver):
    login = LoginPage(driver)
    login.open_page()

    assert login.is_user_id_displayed()
    assert login.is_password_displayed()
    assert login.is_login_displayed()
    assert login.is_reset_displayed()


def test_tc03_successful_login(logged_in_page):
    assert logged_in_page.is_login_successful()


def test_tc04_home_page_title(logged_in_page):
    assert logged_in_page.get_title() == ConfigReader.get_home_title()


def test_tc05_home_page_elements(logged_in_page):
    assert logged_in_page.is_manager_displayed()
    assert logged_in_page.is_new_customer_displayed()