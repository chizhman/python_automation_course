from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_social_sharing_block(browser, wait, url):
    browser.get(url)
    product_card_button = browser.find_element(By.XPATH, '//article[@class="product-miniature js-product-miniature" and @data-id-product="1"]')
    product_card_button.click()

    assert wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "social-sharing"))).is_displayed()


def test_add_to_card_enabled(browser, wait, url):
    browser.get(url)
    product_card_button = browser.find_element(By.XPATH, '//article[@class="product-miniature js-product-miniature" and @data-id-product="1"]')
    product_card_button.click()

    add_to_card_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.add-to-cart")))
    assert add_to_card_button.is_enabled()


def test_empty_comments_block(browser, wait, url):
    browser.get(url)
    product_card_button = browser.find_element(By.XPATH, '//article[@class="product-miniature js-product-miniature" and @data-id-product="1"]')
    product_card_button.click()

    assert wait.until(EC.visibility_of_element_located((By.ID, "empty-product-comment"))).is_displayed()


def test_wishlist_button_check(browser, wait, url):
    browser.get(url)
    product_card_button = browser.find_element(By.XPATH, '//article[@class="product-miniature js-product-miniature" and @data-id-product="1"]')
    product_card_button.click()

    wishlist_add_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.wishlist-button-add")))
    assert wishlist_add_button.is_displayed()
    assert wishlist_add_button.is_enabled()


def test_white_checkbox_is_presence(browser, wait, url):
    browser.get(url)
    product_card_button = browser.find_element(By.XPATH, '//article[@class="product-miniature js-product-miniature" and @data-id-product="1"]')
    product_card_button.click()

    radiobutton = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, 'label[aria-label="White"] input[type="radio"]')))
    assert radiobutton.is_enabled()
