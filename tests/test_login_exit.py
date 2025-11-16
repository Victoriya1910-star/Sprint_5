from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


from locators import Locators
from selenium.webdriver.common.by import By


class TestLoginExit:

 def test_login_exit(self, driver, registration_user_and_login_account):
        driver.find_element(*Locators.PROFILE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.PROFILE_LINK)))
        driver.find_element(*Locators.EXIT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        assert driver.find_element(*Locators.LOGIN_BUTTON_MAIN)