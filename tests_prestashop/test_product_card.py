from pages_prestashop.product_card_page import ProductCardPage


def test_social_sharing_block(browser, wait, url):
    product_card_page = ProductCardPage(browser, wait)
    product_card_page.open_product_card(url)
    assert product_card_page.social_sharing_block_is_displayed()


def test_add_to_card_enabled(browser, wait, url):
    product_card_page = ProductCardPage(browser, wait)
    product_card_page.open_product_card(url)
    assert product_card_page.add_to_cart_button_is_enabled()


def test_empty_comments_block(browser, wait, url):
    product_card_page = ProductCardPage(browser, wait)
    product_card_page.open_product_card(url)
    assert product_card_page.empty_comments_block_is_displayed()


def test_wishlist_button_check(browser, wait, url):
    product_card_page = ProductCardPage(browser, wait)
    product_card_page.open_product_card(url)
    assert product_card_page.wishlist_button_is_displayed_and_enabled()


def test_white_checkbox_is_presence(browser, wait, url):
    product_card_page = ProductCardPage(browser, wait)
    assert product_card_page.white_color_radio_is_enabled()