from locators_prestashop.registration_page_locators import RegistrationPageLocators
from selenium.webdriver.support import expected_conditions as EC


class RegistrationPage:
    def __init__(self, browser, wait):
        self.browser = browser
        self.wait = wait

    def is_title_displayed(self) -> bool:
        title = self.wait.until(EC.visibility_of_element_located(RegistrationPageLocators.CREATE_ACCOUNT_TITLE))
        return title.is_displayed()

    def is_save_button_displayed(self) -> bool:
        button = self.wait.until(EC.element_to_be_clickable(RegistrationPageLocators.SUBMIT))
        return button.is_displayed()

    def is_first_name_displayed(self) -> bool:
        first_name_text = self.wait.until(EC.visibility_of_element_located(RegistrationPageLocators.FIRST_NAME_TEXT))
        input_field = self.wait.until(EC.visibility_of_element_located(RegistrationPageLocators.FIRST_NAME_INPUT))
        return first_name_text.is_displayed() and input_field.is_displayed()

    def get_login_link(self) -> str:
        link = self.wait.until(EC.visibility_of_element_located(RegistrationPageLocators.LOG_IN_INSTEAD))
        return link.get_attribute("href")

    def is_login_link_enabled(self) -> bool:
        link = self.wait.until(EC.visibility_of_element_located(RegistrationPageLocators.LOG_IN_INSTEAD))
        return link.is_enabled()

    def is_show_button_enabled(self) -> bool:
        button = self.wait.until(EC.element_to_be_clickable(RegistrationPageLocators.SHOW_BUTTON))
        return button.is_enabled()