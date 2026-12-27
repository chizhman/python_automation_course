from selenium.webdriver.common.by import By

class RegistrationPageLocators:
    CREATE_ACCOUNT_TITLE = (By.XPATH, "//h1[normalize-space()='Create an account']")
    SUBMIT = (By.XPATH, "//button[normalize-space()='Save' and @type='submit']")
    FIRST_NAME_TEXT = (By.XPATH, "//label[normalize-space()='First name' and @for='field-firstname']")
    FIRST_NAME_INPUT = (By.ID, "field-firstname")
    LOG_IN_INSTEAD = (By.XPATH, "//a[normalize-space()='Log in instead!']")
    SHOW_BUTTON = (By.XPATH, "//button[normalize-space()='Show' and @data-text-show='Show']")