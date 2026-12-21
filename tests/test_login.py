import os

import pytest
from pytest_bdd import given, scenarios, then, when

from pages.login_page import LoginPage

scenarios("../features/login.feature")


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@given("el usuario se encuentra en la página de login")
def open_login(login_page):
    login_page.open()


@given("existe una cuenta de prueba configurada")
def require_account():
    if not (os.getenv("STORE_USER") and os.getenv("STORE_PASSWORD")):
        pytest.skip("Definir STORE_USER y STORE_PASSWORD para probar el login exitoso")


@when("ingresa un usuario válido")
def enter_valid_username(login_page):
    login_page.enter_username(os.environ["STORE_USER"])


@when("ingresa una contraseña válida")
def enter_valid_password(login_page):
    login_page.enter_password(os.environ["STORE_PASSWORD"])


@when("ingresa credenciales incorrectas")
def enter_wrong_credentials(login_page):
    login_page.enter_username("usuario_inexistente_qa")
    login_page.enter_password("password_incorrecta")


@when("presiona el botón de login")
def submit_login(login_page):
    login_page.submit()


@then("debería acceder correctamente a su cuenta")
def verify_login(login_page):
    assert login_page.is_logged_in()


@then("debería visualizar un mensaje de error")
def verify_login_error(login_page):
    assert "Incorrect login or password" in login_page.error_message()
