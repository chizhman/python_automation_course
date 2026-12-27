from pages_prestashop.registration_page import RegistrationPage

VALID_LOGIN_URL = "http://localhost:8081/login"


def test_registration_page_title_display(browser, url, wait):
    registration_page = RegistrationPage(browser, url)
    browser.get(url)
    assert registration_page.is_title_displayed()


def test_save_button_display(browser, url, wait):
    registration_page = RegistrationPage(browser, url)
    browser.get(url)
    assert registration_page.is_save_button_displayed()


def test_first_name_field_display(browser, url, wait):
    registration_page = RegistrationPage(browser, url)
    browser.get(url)
    assert registration_page.is_first_name_displayed()


def test_log_in_instead_link_display(browser, url, wait):
    registration_page = RegistrationPage(browser, url)
    browser.get(url)
    assert registration_page.is_login_link_enabled()
    assert registration_page.get_login_link() == VALID_LOGIN_URL


def test_show_button_display(browser, url, wait):
    registration_page = RegistrationPage(browser, url)
    browser.get(url)
    assert registration_page.is_show_button_enabled()