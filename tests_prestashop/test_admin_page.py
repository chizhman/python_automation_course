from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_email_form_display(browser, url, wait):
    browser.get(url)
    email_form = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[name="email"]')))
    assert email_form.is_displayed()

def test_password_form_display(browser, url, wait):
    browser.get(url)
    password_form = wait.until(EC.visibility_of_element_located((By.ID, 'passwd')))
    assert password_form.is_displayed()

def test_login_button_display(browser, url, wait):
    browser.get(url)
    login_button = wait.until(EC.visibility_of_element_located((By.ID, 'submit_login')))
    assert login_button.is_displayed()

def test_prestashop_logo_display(browser, url, wait):
    browser.get(url)
    prestashop_logo = wait.until(EC.visibility_of_element_located((By.ID, 'logo')))
    assert prestashop_logo.is_displayed()

def test_stay_logged_in_checkbox_display(browser, url, wait):
    browser.get(url)
    stay_logged_in_checkbox = wait.until(EC.visibility_of_element_located((By.ID, 'stay_logged_in')))
    assert stay_logged_in_checkbox.is_displayed()
