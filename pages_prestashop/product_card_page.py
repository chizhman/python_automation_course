from locators_prestashop.main_page_locators import MainPageLocators
from locators_prestashop.product_card_page_locators import ProductCardPageLocators
from selenium.webdriver.support import expected_conditions as EC


class ProductCardPage:
    def __init__(self, browser, wait):
        self.browser = browser
        self.wait = wait
        
    def open_product_card(self, url):
        self.browser.get(url)
        card = self.wait.until(EC.element_to_be_clickable(MainPageLocators.FIRST_PRODUCT_CARD))
        card.click()
        return self

    def social_sharing_block_is_displayed(self) -> bool:
        block = self.wait.until(EC.visibility_of_element_located(ProductCardPageLocators.SOCIAL_SHARING))
        return block.is_displayed()

    def add_to_cart_button_is_enabled(self) -> bool:
        button = self.wait.until(EC.element_to_be_clickable(ProductCardPageLocators.ADD_TO_CART_BUTTON))
        return button.is_enabled()

    def empty_comments_block_is_displayed(self) -> bool:
        block = self.wait.until(EC.visibility_of_element_located(ProductCardPageLocators.EMPTY_COMMENTS))
        return block.is_displayed()

    def wishlist_button_is_displayed_and_enabled(self) -> bool:
        button = self.wait.until(EC.element_to_be_clickable(ProductCardPageLocators.WISHLIST_BUTTON))
        return button.is_displayed() and button.is_enabled()

    def white_color_radio_is_enabled(self) -> bool:
        radio = self.wait.until(EC.presence_of_element_located(ProductCardPageLocators.RADIOBUTTON))
        return radio.is_enabled()

    def add_product_to_cart(self):
        button = self.wait.until(EC.element_to_be_clickable(ProductCardPageLocators.ADD_TO_CART_BUTTON))
        button.click()
        return self

    def added_to_cart_modal_is_displayed(self) -> bool:
        modal = self.wait.until(EC.visibility_of_element_located(ProductCardPageLocators.MODAL_LABEL))
        return modal.is_displayed()

    def proceed_to_checkout(self):
        button = self.wait.until(EC.element_to_be_clickable(ProductCardPageLocators.PROCEED_TO_CHECKOUT))
        button.click()
        return self