from pages_prestashop.main_page import MainPage


def test_carousel_is_displayed(browser, wait, url):
    main_page = MainPage(browser, wait)
    browser.get(url)
    main_page.carousel_block_is_displayed()


def test_search_widget_is_displayed(browser, wait, url):
    main_page = MainPage(browser, wait)
    browser.get(url)
    main_page.search_widget_is_displayed()


def test_banner_image(browser, wait, url):
    main_page = MainPage(browser, wait)
    browser.get(url)
    main_page.banner_image_is_displayed()


def test_all_products_button(browser, wait, url):
    main_page = MainPage(browser, wait)
    browser.get(url)
    main_page.click_all_products_button()
    assert browser.title == "Home"


def test_newsletter_block(browser, wait, url):
    main_page = MainPage(browser, wait)
    browser.get(url)
    main_page.newsletter_block_is_displayed()
