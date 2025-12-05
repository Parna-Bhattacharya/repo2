import pytest
import logging
from selenium import webdriver

# -------- Logging Setup --------
logging.basicConfig(
    filename="logs/test.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    logging.info("Browser opened")
    yield driver
    driver.quit()
    logging.info("Browser closed")
