from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.config_reader import ConfigReader


class LoginPage:

    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, ConfigReader.get_timeout()
        )

    def open_page(self):
        self.driver.get(ConfigReader.get_url())

    def get_title(self):
        return self.driver.title

    def enter_user_id(self, user_id):
        element = self.wait.until(
            EC.visibility_of_element_located(self.USER_ID)
        )
        element.clear()
        element.send_keys(user_id)

    def enter_password(self, password):
        element = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        )
        element.clear()
        element.send_keys(password)

    def get_entered_user_id(self):
        return self.driver.find_element(
            *self.USER_ID
        ).get_attribute("value")

    def get_entered_password(self):
        return self.driver.find_element(
            *self.PASSWORD
        ).get_attribute("value")

    def click_login(self):
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).click()

    def is_user_id_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.USER_ID)
        ).is_displayed()

    def is_password_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        ).is_displayed()

    def is_login_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.LOGIN_BUTTON)
        ).is_displayed()

    def is_reset_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.RESET_BUTTON)
        ).is_displayed()