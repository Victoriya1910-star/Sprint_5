import pytest
from selenium import webdriver
from locators import Locators

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from helper import generate_registration_data


@pytest.fixture(scope = 'function')
def driver():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver
    driver.quit()



@pytest.fixture(scope = 'function')
def registration_user(driver):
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
    return name, email, password


@pytest.fixture(scope = 'function')
def registration_user_and_login_account(driver):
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
    driver.find_element(*Locators.LOGIN_EMAIL_INPUT).send_keys(email)
    driver.find_element(*Locators.LOGIN_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.ORDER_BUTTON)))
    return driver.find_element(*Locators.ORDER_BUTTON)


