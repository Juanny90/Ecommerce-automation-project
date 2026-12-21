import pytest
from pytest_bdd import given, parsers
from selenium import webdriver

from pages.home_page import HomePage
from pages.product_page import ProductPage


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Ejecuta Chrome sin abrir la ventana")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@given("el usuario se encuentra en la página principal")
def open_home_page(driver):
    HomePage(driver).open()


@given(parsers.parse('el usuario tiene el producto "{product_name}" en el carrito'))
def product_in_cart(driver, product_name):
    home = HomePage(driver)
    home.open()
    home.select_product(product_name)
    ProductPage(driver).add_to_cart()
