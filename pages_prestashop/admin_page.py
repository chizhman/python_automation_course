from selenium.webdriver.support import expected_conditions as EC
from locators_prestashop.admin_page_locators import AdminPageLocators


class AdminPage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait


    def email_form_is_displayed(self) -> bool:
        email_input = self.wait.until(EC.visibility_of_element_located(AdminPageLocators.EMAIL_INPUT))
        return email_input.is_displayed()


    def password_form_is_displayed(self) -> bool:
        passwd_input = self.wait.until(EC.visibility_of_element_located(AdminPageLocators.PASSWORD_INPUT))
        return passwd_input.is_displayed()


    def login_button_is_displayed(self) -> bool:
        submit_button = self.wait.until(EC.visibility_of_element_located(AdminPageLocators.SUBMIT))
        return submit_button.is_displayed()


    def prestashop_logo_is_displayed(self) -> bool:
        prestashop_logo = self.wait.until(EC.visibility_of_element_located(AdminPageLocators.LOGO))
        return prestashop_logo.is_displayed()


    def stay_logged_in_checkbox_is_displayed(self) -> bool:
        stay_logged_in_checkbox = self.wait.until(EC.visibility_of_element_located(AdminPageLocators.STAY_LOGGED_IN))
        return stay_logged_in_checkbox.is_displayed()