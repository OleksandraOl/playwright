from playwright.sync_api import Page, expect


def login(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()


def test_sort_products_by_price_low_to_high(page: Page):
    login(page)

    page.locator("[data-test='product-sort-container']").select_option("lohi")

    prices = page.locator("[data-test='inventory-item-price']").all_inner_texts()

    numeric_prices = []
    for price in prices:
        numeric_prices.append(float(price.replace("$", "")))

    assert numeric_prices == sorted(numeric_prices)


def test_sort_products_by_name_a_to_z(page: Page):
    login(page)

    page.locator("[data-test='product-sort-container']").select_option("az")

    names = page.locator("[data-test='inventory-item-name']").all_inner_texts()

    assert names == sorted(names)


def test_sort_products_by_name_z_to_a(page: Page):
    login(page)

    page.locator("[data-test='product-sort-container']").select_option("za")

    names = page.locator("[data-test='inventory-item-name']").all_inner_texts()

    assert names == sorted(names, reverse=True)
