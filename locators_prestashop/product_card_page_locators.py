from selenium.webdriver.common.by import By

class ProductCardPageLocators:
    SOCIAL_SHARING = (By.CLASS_NAME, "social-sharing")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button.add-to-cart")
    EMPTY_COMMENTS = (By.ID, "empty-product-comment")
    WISHLIST_BUTTON = (By.CSS_SELECTOR, "button.wishlist-button-add")
    RADIOBUTTON = (By.CSS_SELECTOR, 'label[aria-label="White"] input[type="radio"]')
    PRODUCT_PRICE = (By.CSS_SELECTOR, "article.product-miniature[data-id-product='7'] span.price")
    MODAL_LABEL = (By.ID, "myModalLabel")
    PROCEED_TO_CHECKOUT = (By.XPATH, "//a[contains(normalize-space(), 'Proceed to checkout')]")
