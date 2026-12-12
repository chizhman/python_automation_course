from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_carousel_is_displayed(browser, wait, url):
    browser.get(url)
    carousel = wait.until(EC.visibility_of_element_located((By.ID, "carousel")))
    assert carousel.is_displayed()

def test_search_widget_is_displayed(browser, wait, url):
    browser.get(url)
    search_widget = wait.until(EC.visibility_of_element_located((By.ID, "search_widget")))
    assert search_widget.is_displayed()

def test_banner_image(browser, wait, url):
    browser.get(url)
    banner_image = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "banner")))
    assert banner_image.is_displayed()

def test_all_products_button(browser, wait, url):
    browser.get(url)
    all_products_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space(text())='All products']")))
    all_products_button.click()
    assert browser.title == "Home"

def test_newsletter_block(browser, wait, url):
    browser.get(url)
    newsletter_block = wait.until(EC.visibility_of_element_located((By.ID, "block-newsletter-label")))
    assert newsletter_block.is_displayed()
