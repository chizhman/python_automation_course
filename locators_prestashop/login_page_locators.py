from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL_INPUT = (By.ID, "field-email")
    PASSWORD_INPUT = (By.ID, "field-password")
    SIGN_IN_BUTTON = (By.ID, "submit-login")