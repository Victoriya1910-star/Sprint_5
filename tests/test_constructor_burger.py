from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import Locators
from selenium.webdriver.common.by import By


class TestSauseConstructorBurger:

    def test_sauce_constructor_burger(self, driver):
        driver.find_element(*Locators.SAUCE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.SAUCE_HEADER)))
        assert driver.find_element(*Locators.SAUCE_HEADER) 


class TestBunConstructorBurger:    

    def test_bun_constructor_burger(self, driver):
        driver.find_element(*Locators.SAUCE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.SAUCE_HEADER)))
        driver.find_element(*Locators.BUN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.BUN_HEADER)))
        assert driver.find_element(*Locators.BUN_HEADER) 


class TestFillingConstructorBurger:

    def test_filling_constructor_burger(self, driver):
        driver.find_element(*Locators.FILLING_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.FILLING_HEADER)))
        assert driver.find_element(*Locators.FILLING_HEADER) 