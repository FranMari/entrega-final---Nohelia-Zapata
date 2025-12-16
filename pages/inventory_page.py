from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class InventoryPage:
    # Selectores
    _INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    _ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, ".inventory_item button")
    _CART_COUNT = (By.CLASS_NAME, "shopping_cart_badge")
    _ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_todos_los_productos(self):
        """Devuelve la lista de elementos de inventario."""
        return self.wait.until(EC.visibility_of_all_elements_located(self._INVENTORY_ITEMS))

    def obtener_nombres_productos(self):
        """Devuelve la lista de nombres de productos en el inventario."""
        elementos = self.wait.until(EC.visibility_of_all_elements_located(self._ITEM_NAME))
        return [el.text for el in elementos]

    def agregar_primer_producto(self):
        """Agrega el primer producto del inventario al carrito."""
        productos = self.wait.until(EC.visibility_of_all_elements_located(self._INVENTORY_ITEMS))
        primer_boton_producto = productos[0].find_element(*self._ADD_TO_CART_BUTTON)
        primer_boton_producto.click()

    def agregar_producto_por_nombre(self, nombre_producto):
        """Agrega un producto al carrito según su nombre."""
        productos = self.wait.until(EC.visibility_of_all_elements_located(self._INVENTORY_ITEMS))
        for producto in productos:
            nombre = producto.find_element(*self._ITEM_NAME).text
            if nombre.strip() == nombre_producto.strip():
                boton = producto.find_element(*self._ADD_TO_CART_BUTTON)
                boton.click()
                break

    def abrir_carrito(self):
        """Abre la página del carrito."""
        self.wait.until(EC.element_to_be_clickable(self._CART_LINK)).click()
        return self

    def obtener_conteo_carrito(self):
        """Devuelve el número de productos en el carrito."""
        try:
            contador_carrito = self.wait.until(EC.visibility_of_element_located(self._CART_COUNT))
            return int(contador_carrito.text)
        except (TimeoutException, NoSuchElementException):
            return 0



