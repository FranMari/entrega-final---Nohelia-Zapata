from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    # Selectores
    _CART_ITEMS = (By.CLASS_NAME, "cart_item")
    _CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_productos_carrito(self):
        """Devuelve la lista de elementos del carrito."""
        return self.wait.until(EC.visibility_of_all_elements_located(self._CART_ITEMS))

    def obtener_nombres_productos_carrito(self):
        """Devuelve la lista de nombres de productos en el carrito."""
        elementos = self.wait.until(EC.visibility_of_all_elements_located(self._CART_ITEM_NAME))
        return [el.text for el in elementos]

    def obtener_nombre_producto_carrito(self):
        """Devuelve el nombre del primer producto en el carrito."""
        elemento = self.wait.until(EC.visibility_of_element_located(self._CART_ITEM_NAME))
        return elemento.text
