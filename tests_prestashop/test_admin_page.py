from pages_prestashop.admin_page import AdminPage


def test_email_form_display(browser, url, wait):
    admin_page = AdminPage(browser, url)
    browser.get(url)
    admin_page.email_form_is_displayed()


def test_password_form_display(browser, url, wait):
    admin_page = AdminPage(browser, url)
    browser.get(url)
    admin_page.password_form_is_displayed()


def test_login_button_display(browser, url, wait):
    admin_page = AdminPage(browser, url)
    browser.get(url)
    admin_page.login_button_is_displayed()


def test_prestashop_logo_display(browser, url, wait):
    admin_page = AdminPage(browser, url)
    browser.get(url)
    admin_page.prestashop_logo_is_displayed()


def test_stay_logged_in_checkbox_display(browser, url, wait):
    admin_page = AdminPage(browser, url)
    browser.get(url)
    admin_page.stay_logged_in_checkbox_is_displayed()
