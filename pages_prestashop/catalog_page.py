from locators_prestashop.catalog_page_locators import CatalogPageLocators
from selenium.webdriver.support import expected_conditions as EC


class CatalogPage:
    def __init__(self, browser, wait):
        self.browser = browser
        self.wait = wait

    def open_accessories_page(self, browser, accessories_button):
        accessories_button.click()
        assert browser.title == "Accessories"
        return self

    def get_product_price_text(self) -> str:
        price = self.wait.until(EC.visibility_of_element_located(CatalogPageLocators.PRODUCT_PRICE))
        return price.text.strip()

    def suppliers_filters_is_displayed(self) -> bool:
        block = self.wait.until(EC.visibility_of_element_located(CatalogPageLocators.SUPPLIERS_BLOCK))
        return block.is_displayed()

    def filters_block_is_displayed(self) -> bool:
        block = self.wait.until(EC.visibility_of_element_located(CatalogPageLocators.FILTERS_WRAPPER))
        return block.is_displayed()

    def home_accessories_name_is_displayed(self) -> bool:
        link = self.wait.until(EC.element_to_be_clickable(CatalogPageLocators.HOME_ACCESSORIES_BUTTON))
        return link.is_displayed()

    def home_accessories_image_is_displayed(self) -> bool:
        image = self.wait.until(EC.visibility_of_element_located(CatalogPageLocators.HOME_ACCESSORIES_IMAGE))
        return image.is_displayed()

    def category_description_is_displayed(self) -> bool:
        block = self.wait.until(EC.visibility_of_element_located(CatalogPageLocators.CATEGORY_DESCRIPTION))
        return block.is_displayed()

    def products_block_is_displayed(self) -> bool:
        block = self.wait.until(EC.visibility_of_element_located(CatalogPageLocators.PRODUCTS_BLOCK))
        return block.is_displayed()