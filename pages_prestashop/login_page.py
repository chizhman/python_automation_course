from locators_prestashop.login_page_locators import LoginPageLocators
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def enter_email(self, email: str):
        field = self.wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
        field.send_keys(email)
        return self

    def enter_password(self, passwd: str):
        field = self.wait.until(EC.visibility_of_element_located(LoginPageLocators.PASSWORD_INPUT))
        field.send_keys(passwd)
        return self

    def log_in_account(self):
        button = self.wait.until(EC.element_to_be_clickable(LoginPageLocators.SIGN_IN_BUTTON))
        button.click()
        return self