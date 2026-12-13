from locators_prestashop.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def carousel_block_is_displayed(self):
        carousel = self.wait.until(EC.visibility_of_element_located(MainPageLocators.CAROUSEL))
        assert carousel.is_displayed()

    def search_widget_is_displayed(self):
        search_widget = self.wait.until(EC.visibility_of_element_located(MainPageLocators.SEARCH_WIDGET))
        assert search_widget.is_displayed()

    def banner_image_is_displayed(self):
        banner_image = self.wait.until(EC.visibility_of_element_located(MainPageLocators.BANNER))
        assert banner_image.is_displayed()

    def click_all_products_button(self):
        all_products_button = self.wait.until(EC.element_to_be_clickable(MainPageLocators.ALL_PRODUCTS))
        all_products_button.click()

    def newsletter_block_is_displayed(self):
        newsletter_block = self.wait.until(EC.visibility_of_element_located(MainPageLocators.NEWSLETTER_LABEL))
        assert newsletter_block.is_displayed()

    def open_login_page(self):
        link = self.wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_LINK))
        link.click()
        return self

    def login_button_is_displayed(self) -> bool:
        element = self.wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_LINK))
        return element.is_displayed()

    def account_info_is_displayed(self) -> bool:
        element = self.wait.until(EC.visibility_of_element_located(MainPageLocators.ACCOUNT_INFO))
        return element.is_displayed()

    def logout(self):
        button = self.wait.until(EC.element_to_be_clickable(MainPageLocators.SIGN_OUT_BUTTON))
        button.click()
        return self

    def get_product_price_text(self) -> str:
        price = self.wait.until(EC.visibility_of_element_located(MainPageLocators.PRODUCT_PRICE))
        return price.text.strip()

    def switch_currency_to_usd(self):
        currency_button = self.wait.until(EC.element_to_be_clickable(MainPageLocators.CURRENCY_BUTTON))
        currency_button.click()
        usd_option = self.wait.until(EC.element_to_be_clickable(MainPageLocators.USD_CURRENCY))
        usd_option.click()
        return self