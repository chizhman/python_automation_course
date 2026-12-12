from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_login_and_logout(browser, wait, url, credentials_for_login):
    email = credentials_for_login["email"]
    passwd = credentials_for_login["passwd"]

    browser.get(url)

    log_in_open_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@title='Log in to your customer account']")))
    log_in_open_button.click()

    email_input = wait.until(EC.visibility_of_element_located((By.ID, "field-email")))
    email_input.send_keys(email)
    passwd_input = wait.until(EC.visibility_of_element_located((By.ID, "field-password")))
    passwd_input.send_keys(passwd)
    sign_in_button = wait.until(EC.element_to_be_clickable((By.ID, 'submit-login')))
    sign_in_button.click()
    account_info_note = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[@title='View my customer account']")))
    assert account_info_note.is_displayed()

    sign_out_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Sign out']")))
    sign_out_button.click()
    log_in_open_after_logout_button = wait.until(EC.visibility_of_element_located((By.XPATH, "//a[@title='Log in to your customer account']")))
    assert log_in_open_after_logout_button.is_displayed()


def test_adding_to_cart(browser, wait, url):
    browser.get(url)
    product_card_button = browser.find_element(By.XPATH, '//article[@class="product-miniature js-product-miniature" and @data-id-product="1"]')
    product_card_button.click()

    add_to_card_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.add-to-cart")))
    assert add_to_card_button.is_enabled()
    add_to_card_button.click()
    modal_label_of_added_product = wait.until(EC.visibility_of_element_located((By.ID, "myModalLabel")))
    assert modal_label_of_added_product.is_displayed()

    proceed_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(normalize-space(), 'Proceed to checkout')]")))
    proceed_button.click()
    cart_items = browser.find_elements(By.CSS_SELECTOR, "li.cart-item")
    assert len(cart_items) > 0


def test_price_change_on_main_page(browser, wait, url):
    browser.get(url)
    first_price = browser.find_element(By.CSS_SELECTOR, "article.product-miniature[data-id-product='1'] span.price")
    first_price_text = first_price.text.strip()

    currency_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[aria-label="Currency dropdown"]')))
    currency_button.click()
    usd_currency = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[title="US Dollar"]')))
    usd_currency.click()

    change_price_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "article.product-miniature[data-id-product='1'] span.price")))
    assert not first_price_text == change_price_text


def test_price_change_on_catalog_page(browser, wait, url, accessories_button):
    accessories_button.click()
    assert browser.title == "Accessories"

    first_price = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "article.product-miniature[data-id-product='7'] span.price")))
    first_price_text = first_price.text.strip()

    currency_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[aria-label="Currency dropdown"]')))
    currency_button.click()
    usd_currency = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[title="US Dollar"]')))
    usd_currency.click()

    change_price_text = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "article.product-miniature[data-id-product='7'] span.price")))
    assert not first_price_text == change_price_text

