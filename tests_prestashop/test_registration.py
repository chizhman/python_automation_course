from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_registration_page_title_display(browser, url, wait):
    browser.get(url)
    registration_page_title = wait.until(EC.visibility_of_element_located((By.XPATH, "//h1[normalize-space()='Create an account']")))
    assert registration_page_title.is_displayed()

def test_save_button_display(browser, url, wait):
    browser.get(url)
    save_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Save' and @type='submit']")))
    assert save_button.is_displayed()

def test_first_name_field_display(browser, url, wait):
    browser.get(url)
    first_name_text = wait.until(EC.visibility_of_element_located((By.XPATH, "//label[normalize-space()='First name' and @for='field-firstname']")))
    first_name_input = wait.until(EC.visibility_of_element_located((By.ID, "field-firstname")))
    assert first_name_text.is_displayed()
    assert first_name_input.is_displayed()

def test_log_in_instead_link_display(browser, url, wait):
    browser.get(url)
    login_link = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[normalize-space()='Log in instead!']")))
    assert login_link.is_enabled()

    valid_link = "http://localhost:8081/login"
    actual_link = login_link.get_attribute("href")
    assert actual_link == valid_link

def test_show_button_display(browser, url, wait):
    browser.get(url)
    show_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Show' and @data-text-show='Show']")))
    assert show_button.is_enabled()