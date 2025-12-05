import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from all_locators.locators import LoginLocators

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        logging.info("Opening SauceDemo login page")
        self.driver.get("https://www.saucedemo.com/")

    def enter_username(self, text):
        logging.info(f"Entering username: {text}")
        self.wait.until(EC.presence_of_element_located(LoginLocators.USERNAME)).send_keys(text)

    def enter_password(self, text):
        logging.info(f"Entering password: {text}")
        self.wait.until(EC.presence_of_element_located(LoginLocators.PASSWORD)).send_keys(text)

    def click_login(self):
        logging.info("Clicking Login button")
        self.wait.until(EC.element_to_be_clickable(LoginLocators.LOGIN_BTN)).click()

    def get_error_message(self):
        logging.info("Getting error message")
        return self.wait.until(EC.visibility_of_element_located(LoginLocators.ERROR_MSG)).text
