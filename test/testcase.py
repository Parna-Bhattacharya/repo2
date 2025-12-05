from pages.login_page import LoginPage
import logging

def test_invalid_login(driver):
    login = LoginPage(driver)

    login.open()
    login.enter_username("invalid_user")
    login.enter_password("wrong_password")
    login.click_login()

    error = login.get_error_message()

    logging.info(f"Error message shown: {error}")

    assert "do not match any user" in error.lower()
