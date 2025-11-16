from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


from locators import Locators
from selenium.webdriver.common.by import By


class TestNavigationToPersonalAccount:

    def test_transition_to_personal_account(self, driver, registration_user_and_login_account):
        driver.find_element(*Locators.PROFILE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.PROFILE_LINK)))
        assert driver.current_url == "https://stellarburgers.education-services.ru/account/profile"
          

class TestNavigationToConstructor:
   
    def test_transition_from_personal_account_to_the_designer(self, driver, registration_user_and_login_account):
        driver.find_element(*Locators.PROFILE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.PROFILE_LINK)))
        driver.find_element(*Locators.CONSTRUCTION_LINK).click()
        assert driver.find_element(*Locators.ORDER_BUTTON)

    
class TestNavigationToLogoStellarBurgers:

    def test_transition_from_personal_account_to_logo(self, driver, registration_user_and_login_account):
        driver.find_element(*Locators.PROFILE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((Locators.PROFILE_LINK)))
        driver.find_element(*Locators.LOGO_STELLAR_BURGERS).click()
        assert driver.find_element(*Locators.ORDER_BUTTON)