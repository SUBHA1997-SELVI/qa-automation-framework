import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

def test_login_logout(driver):   # 👈 pass driver here

    wait = WebDriverWait(driver, 10)

    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)

    # login
    wait.until(EC.presence_of_element_located(login.username))
    login.enter_username("tomsmith")
    login.enter_password("SuperSecretPassword!")
    login.click_login()

    # verify login
    wait.until(EC.presence_of_element_located(login.message))
    assert "You logged into a secure area!" in login.get_message()

    # logout
    wait.until(EC.element_to_be_clickable(login.logout_btn))
    login.click_logout()

    # verify logout
    wait.until(EC.presence_of_element_located(login.message))
    assert "You logged out of the secure area!" in login.get_message()