from selenium.webdriver.common.by import By

class MainPageLocators:
    CAROUSEL = (By.ID, "carousel")
    SEARCH_WIDGET = (By.ID, "search_widget")
    BANNER = (By.CLASS_NAME, "banner")
    ALL_PRODUCTS = (By.XPATH, "//a[normalize-space(text())='All products']")
    NEWSLETTER_LABEL = (By.ID, "block-newsletter-label")
    FIRST_PRODUCT_CARD = (By.XPATH, '//article[@class="product-miniature js-product-miniature" and @data-id-product="1"]')
    LOGIN_LINK = (By.XPATH, "//a[@title='Log in to your customer account']")
    ACCOUNT_INFO = (By.XPATH, "//a[@title='View my customer account']")
    SIGN_OUT_BUTTON = (By.XPATH, "//a[normalize-space()='Sign out']")
    CURRENCY_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="Currency dropdown"]')
    USD_CURRENCY = (By.CSS_SELECTOR, 'a[title="US Dollar"]')
    PRODUCT_PRICE = (By.CSS_SELECTOR, "article.product-miniature[data-id-product='1'] span.price")
