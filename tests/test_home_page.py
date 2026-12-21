from pytest_bdd import scenarios, then

from pages.home_page import HomePage

scenarios("../features/home_page.feature")


@then("debería visualizar la página principal")
def verify_home_page(driver):
    assert HomePage(driver).is_displayed()
