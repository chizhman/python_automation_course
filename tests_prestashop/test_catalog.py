from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC



def test_filters_suppliers_display(browser, wait, url, accessories_button):
    accessories_button.click()
    assert browser.title == "Accessories"
    assert wait.until(EC.visibility_of_element_located((By.ID, "search_filters_suppliers"))).is_displayed()

def test_filters_block_display(browser, wait, url, accessories_button):
    accessories_button.click()
    assert browser.title == "Accessories"
    assert wait.until(EC.visibility_of_element_located((By.ID, "search_filters_wrapper"))).is_displayed()

def test_home_accessories_display(browser, wait, accessories_button):
    accessories_button.click()
    assert browser.title == "Accessories"
    home_accessories_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//a[@class="subcategory-name" and normalize-space()="Home Accessories"]')))
    assert home_accessories_button.is_displayed()
    home_accessories_image = wait.until(EC.visibility_of_element_located((By.XPATH,'//a[@title="Home Accessories"]')))
    assert home_accessories_image.is_displayed()

def test_category_description_check(browser, wait, url, accessories_button):
    accessories_button.click()
    assert browser.title == "Accessories"
    assert wait.until(EC.visibility_of_element_located((By.ID, "category-description"))).is_displayed()

def test_products_block_display(browser, wait, url, accessories_button):
    accessories_button.click()
    assert browser.title == "Accessories"
    assert wait.until(EC.visibility_of_element_located((By.ID, "products"))).is_displayed()

