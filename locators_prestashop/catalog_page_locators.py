from selenium.webdriver.common.by import By

class CatalogPageLocators:
    SUPPLIERS_BLOCK = (By.ID, "search_filters_suppliers")
    FILTERS_WRAPPER = (By.ID, "search_filters_wrapper")
    HOME_ACCESSORIES_BUTTON = (By.XPATH, '//a[@class="subcategory-name" and normalize-space()="Home Accessories"]')
    HOME_ACCESSORIES_IMAGE = (By.XPATH,'//a[@title="Home Accessories"]')
    CATEGORY_DESCRIPTION = (By.ID, "category-description")
    PRODUCTS_BLOCK = (By.ID, "products")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "article.product-miniature[data-id-product='7'] span.price")