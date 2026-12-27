from pages_prestashop.catalog_page import CatalogPage


def test_filters_suppliers_display(browser, wait, url, accessories_button):
    catalog_page = CatalogPage(browser, wait)
    catalog_page.open_accessories_page(browser, accessories_button)
    assert catalog_page.suppliers_filters_is_displayed()


def test_filters_block_display(browser, wait, url, accessories_button):
    catalog_page = CatalogPage(browser, wait)
    catalog_page.open_accessories_page(browser, accessories_button)
    assert catalog_page.filters_block_is_displayed()


def test_home_accessories_display(browser, wait, accessories_button):
    catalog_page = CatalogPage(browser, wait)
    catalog_page.open_accessories_page(browser, accessories_button)
    assert catalog_page.home_accessories_image_is_displayed() and catalog_page.home_accessories_name_is_displayed()

def test_category_description_check(browser, wait, url, accessories_button):
    catalog_page = CatalogPage(browser, wait)
    catalog_page.open_accessories_page(browser, accessories_button)
    assert catalog_page.category_description_is_displayed()


def test_products_block_display(browser, wait, url, accessories_button):
    catalog_page = CatalogPage(browser, wait)
    catalog_page.open_accessories_page(browser, accessories_button)
    assert catalog_page.products_block_is_displayed()

