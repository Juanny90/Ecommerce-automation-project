from pytest_bdd import parsers, scenarios, then, when

from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.search_page import SearchPage

scenarios("../features/search_product.feature")


@when(parsers.parse('busca el producto "{product_name}"'))
def search_product(driver, product_name):
    HomePage(driver).search(product_name)


# Con un único resultado, la tienda abre directamente la página del producto.
@then(parsers.parse('debería visualizar el producto "{product_name}"'))
def verify_product(driver, product_name):
    assert ProductPage(driver).name() == product_name


@then("debería visualizar un mensaje indicando que no hay resultados")
def verify_no_results(driver):
    assert SearchPage(driver).has_no_results_message()
