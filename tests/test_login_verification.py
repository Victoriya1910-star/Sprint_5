from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
  

from helper import generate_registration_data
from locators import Locators
from selenium.webdriver.common.by import By


class TestAccountLogin:

    def test_successful_account_login_with_valid_data(self, driver,registration_user):

        name, email, password = registration_user
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        driver.find_element(*Locators.LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.ORDER_BUTTON)))
        assert driver.find_element(*Locators.ORDER_BUTTON)


class TestLoginFromPersonalAccountButton:

    def test_login_from_personal_account_button(self, driver, registration_user):
        driver.find_element(*Locators.PROFILE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_HEADER)))
        name, email, password = registration_user
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        driver.find_element(*Locators.LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.ORDER_BUTTON)))
        assert driver.find_element(*Locators.ORDER_BUTTON)

class TestLoginFromRegistrationForm:

    def test_login_from_registration_form_link(self, driver):
        name, email, password = generate_registration_data()
        driver.find_element(*Locators.ACCOUNT_LOGIN).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        driver.find_element(*Locators.REGISTRATION_LINK).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.REGISTRATION_BUTTON)))
        driver.find_element(*Locators.BUTTON_LOGIN_IN_REGISTRATION).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN))) # перешли к форме Вход
        driver.find_element(*Locators.REGISTRATION_LINK).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.REGISTRATION_BUTTON)))
        driver.find_element(*Locators.REG_NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.REG_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.REGISTRATION_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        driver.find_element(*Locators.LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.ORDER_BUTTON)))
        assert driver.find_element(*Locators.ORDER_BUTTON)
        

class TestLoginFromPasswordRecoveryForm:

    def test_login_from_password_recovery_form_link(self, driver):
        name, email, password = generate_registration_data()
        driver.find_element(*Locators.ACCOUNT_LOGIN).click()        
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable((Locators.PASSWORD_RECOVERY_BUTTON)))
        driver.find_element(*Locators.PASSWORD_RECOVERY_BUTTON).click()        
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable((Locators.LOGIN_BUTTON_PASS_REC)))
        driver.find_element(*Locators.LOGIN_BUTTON_PASS_REC).click()        
        driver.find_element(*Locators.REGISTRATION_LINK).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.REGISTRATION_BUTTON)))
        driver.find_element(*Locators.REG_NAME_INPUT).send_keys(name)
        driver.find_element(*Locators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.REG_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.REGISTRATION_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.LOGIN_BUTTON_MAIN)))
        driver.find_element(*Locators.LOGIN_EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.ORDER_BUTTON)))
        assert driver.find_element(*Locators.ORDER_BUTTON)