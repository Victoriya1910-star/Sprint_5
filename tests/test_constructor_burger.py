import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from locators import Locators
from selenium.webdriver.common.by import By


constructor_tabs_data = [(Locators.SAUCE_BUTTON, Locators.SAUCE_HEADER),(Locators.FILLING_BUTTON, Locators.FILLING_HEADER)]

class TestConstructorBurgerTabs:

    @pytest.mark.parametrize("tab_button_locator, tab_header_locator", constructor_tabs_data)
    def test_constructor_tab_visibility(self, driver, tab_button_locator, tab_header_locator):
        driver.find_element(*tab_button_locator).click()
        #clickable_element = WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(tab_button_locator))
        #clickable_element.click()
        header_element = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(tab_header_locator))
        assert header_element.is_displayed()


class TestBunConstructorBurger:    

    def test_bun_constructor_burger(self, driver):
        driver.find_element(*Locators.SAUCE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.SAUCE_HEADER)))
        driver.find_element(*Locators.BUN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.BUN_HEADER)))
        assert driver.find_element(*Locators.BUN_HEADER).is_displayed()

