from playwright.sync_api import Page, expect


def login(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()


def test_valid_login(page: Page):
    login(page)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator("[data-test='title']")).to_have_text("Products")


def test_invalid_login_shows_error(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test='username']").fill("wrong_user")
    page.locator("[data-test='password']").fill("wrong_password")
    page.locator("[data-test='login-button']").click()

    expect(page.locator("[data-test='error']")).to_be_visible()


def test_empty_login_shows_error(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test='login-button']").click()

    expect(page.locator("[data-test='error']")).to_contain_text("Username is required")


def test_products_are_visible_after_login(page: Page):
    login(page)

    expect(page.locator("[data-test='inventory-item']")).to_have_count(6)


def test_add_backpack_to_cart(page: Page):
    login(page)

    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()

    expect(page.locator("[data-test='shopping-cart-badge']")).to_have_text("1")


def test_remove_item_from_cart(page: Page):
    login(page)

    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='remove-sauce-labs-backpack']").click()

    expect(page.locator("[data-test='shopping-cart-badge']")).to_have_count(0)


def test_cart_price_matches_inventory_price(page: Page):
    login(page)

    item = page.locator("[data-test='inventory-item']").filter(has_text="Sauce Labs Backpack")
    inventory_price = item.locator("[data-test='inventory-item-price']").inner_text()

    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()

    cart_price = page.locator("[data-test='inventory-item-price']").inner_text()

    assert cart_price == inventory_price


def test_checkout_with_valid_information(page: Page):
    login(page)

    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()
    page.locator("[data-test='checkout']").click()

    page.locator("[data-test='firstName']").fill("Olena")
    page.locator("[data-test='lastName']").fill("Test")
    page.locator("[data-test='postalCode']").fill("84044")
    page.locator("[data-test='continue']").click()

    expect(page.locator("[data-test='title']")).to_have_text("Checkout: Overview")


def test_checkout_missing_first_name_shows_error(page: Page):
    login(page)

    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()
    page.locator("[data-test='checkout']").click()

    page.locator("[data-test='lastName']").fill("Test")
    page.locator("[data-test='postalCode']").fill("84044")
    page.locator("[data-test='continue']").click()

    expect(page.locator("[data-test='error']")).to_contain_text("First Name is required")


def test_logout_returns_to_login_page(page: Page):
    login(page)

    page.locator("#react-burger-menu-btn").click()
    page.locator("[data-test='logout-sidebar-link']").click()

    expect(page.locator("[data-test='login-button']")).to_be_visible()