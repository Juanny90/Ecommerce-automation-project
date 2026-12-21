from pytest_bdd import parsers, scenarios, then, when

from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.product_page import ProductPage

scenarios("../features/shopping_cart.feature")


@when(parsers.parse('selecciona el producto "{product_name}"'))
def select_product(driver, product_name):
    HomePage(driver).select_product(product_name)


@when("agrega el producto al carrito")
def add_to_cart(driver):
    ProductPage(driver).add_to_cart()


@when(parsers.parse('modifica la cantidad del producto a "{quantity}"'))
def change_quantity(driver, quantity):
    CartPage(driver).change_quantity(quantity)


@when("elimina el producto del carrito")
def remove_product(driver):
    CartPage(driver).remove_product()


@then(parsers.parse('el producto "{product_name}" debería aparecer en el carrito'))
def verify_product_in_cart(driver, product_name):
    assert product_name in CartPage(driver).product_names()


@then(parsers.parse('la cantidad del producto debería ser "{quantity}"'))
def verify_quantity(driver, quantity):
    assert CartPage(driver).quantity() == quantity


@then("el carrito debería estar vacío")
def verify_empty_cart(driver):
    assert CartPage(driver).is_empty()
