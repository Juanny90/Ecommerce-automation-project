# Ecommerce Automation Project

Pruebas end-to-end de [Automation Test Store](https://automationteststore.com/) con Selenium y Python. Los escenarios están escritos en Gherkin, se ejecutan con Pytest (`pytest-bdd`) y usan el patrón Page Object Model.

## Escenarios

| Feature | Qué se prueba |
|---|---|
| Página principal | Carga de la tienda |
| Búsqueda | Producto existente y producto inexistente |
| Login | Acceso correcto y credenciales incorrectas |
| Carrito | Agregar uno o dos productos, cambiar la cantidad y eliminar |
| Checkout | Acceso como invitado y carga de los datos obligatorios, sin confirmar la orden |

## Estructura

```
features/          Escenarios en Gherkin
pages/             Page Objects: localizadores y acciones de cada página
tests/             Pasos que conectan los escenarios con los Page Objects
conftest.py        Navegador y pasos compartidos
```

## Instalación (Windows)

Requiere Python 3.8 o superior y Google Chrome. Selenium descarga el driver automáticamente.

```powershell
git clone https://github.com/Juanny90/Ecommerce-automation-project.git
cd Ecommerce-automation-project
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución

```powershell
pytest                              # todas las pruebas
pytest --headless                   # sin abrir la ventana de Chrome
pytest tests/test_shopping_cart.py  # una sola feature
```

El login exitoso necesita una cuenta creada en la tienda. Sin estas variables, ese escenario se omite:

```powershell
$env:STORE_USER = "tu_usuario"
$env:STORE_PASSWORD = "tu_password"
```
