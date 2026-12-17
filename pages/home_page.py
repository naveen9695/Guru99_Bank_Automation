from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.config_reader import ConfigReader


class HomePage:

    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver, ConfigReader.get_timeout()
        )

    def get_title(self):
        return self.driver.title

    def is_login_successful(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.MANAGER_LINK
            )
        ).is_displayed()

    def is_manager_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.MANAGER_LINK
            )
        ).is_displayed()

    def is_new_customer_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.NEW_CUSTOMER_LINK
            )
        ).is_displayed()