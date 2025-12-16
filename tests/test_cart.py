import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

@pytest.mark.parametrize("usuario,password", [("standard_user", "secret_sauce")])
def test_cart(login_in_driver, usuario, password):
    driver = login_in_driver
    
    # Login
    LoginPage(driver).login_completo(usuario, password)

    # Agregar al carrito el primer producto
    inventory_page = InventoryPage(driver)
    inventory_page.agregar_primer_producto()

    # Abrir el carrito
    inventory_page.abrir_carrito()

    # Validar que el producto está en el carrito
    cart_page = CartPage(driver)
    productos_en_carrito = cart_page.obtener_productos_carrito()
    assert len(productos_en_carrito) == 1, "El carrito debería tener 1 producto después de agregar"
