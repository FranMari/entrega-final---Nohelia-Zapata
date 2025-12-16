import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.lector_json import leer_json_productos

RUTA_JSON = "datos/productos.json"

@pytest.mark.parametrize("usuario,password", [("standard_user", "secret_sauce")])
@pytest.mark.parametrize("nombre_producto", leer_json_productos(RUTA_JSON))
def test_cart_json(login_in_driver, usuario, password, nombre_producto):
    driver = login_in_driver
    
    # Login
    LoginPage(driver).login_completo(usuario, password)

    # Agregar al carrito el producto por nombre
    inventory_page = InventoryPage(driver)
    inventory_page.agregar_producto_por_nombre(nombre_producto)

    # Abrir el carrito
    inventory_page.abrir_carrito()

    # Validar que el producto está en el carrito
    cart_page = CartPage(driver)
    assert cart_page.obtener_nombre_producto_carrito() == nombre_producto, \
        f"El producto en el carrito no coincide con el esperado: {nombre_producto}"
