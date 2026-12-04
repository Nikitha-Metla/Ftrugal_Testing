import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


BASE_URL = "https://www.saucedemo.com/"
VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"


def test_login_happy_path(driver):
    LoginPage(driver).open().login(VALID_USER, VALID_PASSWORD)
    InventoryPage(driver).wait_until_loaded()
    assert driver.current_url == BASE_URL + "inventory.html"


@pytest.mark.parametrize(
    "case_index",
    [0, 1],
    ids=["locked-out-user", "wrong-password"]
)
def test_login_negative_cases(driver, negative_login_cases, case_index):
    case = negative_login_cases[case_index]
    login = LoginPage(driver).open()
    login.login(case["username"], case["password"])
    assert login.error_text() == case["expected_error"]


def test_add_two_products_and_verify_cart(driver):
    LoginPage(driver).open().login(VALID_USER, VALID_PASSWORD)
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()

    expected = {
        "Sauce Labs Backpack": 29.99,
        "Sauce Labs Bike Light": 9.99,
    }
    for product_name in expected:
        inventory.add_product(product_name)

    assert inventory.cart_count() == "2"
    inventory.open_cart()

    actual_items = CartPage(driver).get_items()
    actual = {name: price for name, price in actual_items}
    assert actual == expected


def test_checkout_totals_and_order_confirmation(driver):
    LoginPage(driver).open().login(VALID_USER, VALID_PASSWORD)
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()
    inventory.add_product("Sauce Labs Backpack")
    inventory.add_product("Sauce Labs Bike Light")
    inventory.open_cart()

    cart = CartPage(driver)
    assert len(cart.get_items()) == 2
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.enter_customer_details("Nikitha", "Metla", "515001")
    item_total, tax, total = checkout.totals()

    assert round(item_total + tax, 2) == round(total, 2)
    confirmation = checkout.finish_order()
    assert confirmation == "Thank you for your order!"


def test_checkout_empty_first_name_validation(driver):
    LoginPage(driver).open().login(VALID_USER, VALID_PASSWORD)
    inventory = InventoryPage(driver)
    inventory.wait_until_loaded()
    inventory.add_product("Sauce Labs Backpack")
    inventory.open_cart()

    CartPage(driver).checkout()
    checkout = CheckoutPage(driver)
    checkout.enter_customer_details("", "Metla", "515001")

    assert checkout.error_text() == "Error: First Name is required"
