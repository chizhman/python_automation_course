from locators_prestashop.cart_page_locators import CartPageLocators


class CartPage:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def has_one_item_or_more(self) -> bool:
        items = self.driver.find_elements(*CartPageLocators.CART_ITEM)
        return len(items) > 0