from pytest_bdd import given, scenarios, then, when

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

scenarios("../features/checkout.feature")

GUEST = {
    "firstname": "Test",
    "lastname": "Automation",
    "email": "test.automation@example.com",
    "address_1": "123 Test Street",
    "city": "London",
    "postcode": "SW1A 1AA",
}


@given("inició el checkout como invitado")
@when("inicia el checkout como invitado")
def start_checkout(driver):
    CartPage(driver).checkout()
    CheckoutPage(driver).continue_as_guest()


@when("completa los datos obligatorios")
def complete_required_data(driver):
    CheckoutPage(driver).fill_guest_form(GUEST, region="Greater London")


@then("debería visualizar el formulario de checkout")
def verify_checkout(driver):
    assert CheckoutPage(driver).is_guest_form_displayed()


# No se confirma la orden: el escenario termina en el último paso previo.
@then("debería poder confirmar la compra")
def verify_can_confirm(driver):
    assert CheckoutPage(driver).can_confirm_order()
