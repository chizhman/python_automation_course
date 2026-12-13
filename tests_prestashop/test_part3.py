from pages_prestashop.main_page import MainPage
from pages_prestashop.login_page import LoginPage
from pages_prestashop.product_card_page import ProductCardPage
from pages_prestashop.cart_page import CartPage
from pages_prestashop.catalog_page import CatalogPage


def test_login_and_logout(browser, wait, url, credentials_for_login):
    main_page = MainPage(browser, wait)
    login_page = LoginPage(browser, wait)

    browser.get(url)
    main_page.open_login_page()
    login_page\
        .enter_email(credentials_for_login["email"])\
        .enter_password(credentials_for_login["passwd"])\
        .log_in_account()
    assert main_page.account_info_is_displayed()

    main_page.logout()
    assert main_page.login_button_is_displayed()


def test_adding_to_cart(browser, wait, url):
    product_card_page = ProductCardPage(browser, wait)
    cart_page = CartPage(browser, wait)

    browser.get(url)
    product_card_page.open_product_card(url)
    product_card_page.add_product_to_cart()
    assert product_card_page.added_to_cart_modal_is_displayed()

    product_card_page.proceed_to_checkout()
    assert cart_page.has_one_item_or_more()


def test_price_change_on_main_page(browser, wait, url):
    main_page = MainPage(browser, wait)

    browser.get(url)
    first_price = main_page.get_product_price_text()
    main_page.switch_currency_to_usd()

    change_price = main_page.get_product_price_text()
    assert not first_price == change_price


def test_price_change_on_catalog_page(browser, wait, url, accessories_button):
    main_page = MainPage(browser, wait)
    catalog_page = CatalogPage(browser, wait)

    catalog_page.open_accessories_page(browser, accessories_button)
    first_price = catalog_page.get_product_price_text()
    main_page.switch_currency_to_usd()

    change_price = catalog_page.get_product_price_text()
    assert not first_price == change_price

