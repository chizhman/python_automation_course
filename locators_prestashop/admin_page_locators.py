from selenium.webdriver.common.by import By

class AdminPageLocators:
    EMAIL_INPUT = (By.CSS_SELECTOR, 'input[name="email"]')
    PASSWORD_INPUT = (By.ID, 'passwd')
    SUBMIT = (By.ID, 'submit_login')
    LOGO = (By.ID, 'logo')
    STAY_LOGGED_IN = (By.ID, 'stay_logged_in')