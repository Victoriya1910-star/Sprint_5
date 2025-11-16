from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


from helper import generate_registration_data
from locators import Locators
from selenium.webdriver.common.by import By


class TestSuccessfulRegistration:

    def test_successful_registration_with_valid_data(self,driver):
        name, email, password = generate_registration_data()
        driver.find_element(*Locators.ACCOUNT_LOGIN).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        driver.find_element(*Locators.REGISTRATION_LINK).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.REGISTRATION_BUTTON)))
        driver.find_element(*Locators.REG_NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.REG_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.REGISTRATION_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        assert driver.find_element(*Locators.LOGIN_HEADER) 


class TestRegistrationFailed:

    def test_registration_with_an_incorrect_password(self,driver):
        name, email, password = generate_registration_data()
        driver.find_element(*Locators.ACCOUNT_LOGIN).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        driver.find_element(*Locators.REGISTRATION_LINK).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.REGISTRATION_BUTTON)))
        driver.find_element(*Locators.REG_NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.REG_PASSWORD_INPUT).send_keys('aaa4')
        driver.find_element(*Locators.REGISTRATION_BUTTON).click()
        reg_text_element = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.PASSWORD_ERORR_TEXT))
        assert reg_text_element.text == 'Некорректный пароль'
