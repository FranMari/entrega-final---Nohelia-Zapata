import pytest
from utils.datos import leer_csv_login
from pages.login_page import LoginPage
from utils.logger import logger  # si ya devuelve un objeto logger

@pytest.mark.parametrize("usuario,password,debe_funcionar", leer_csv_login("datos/data_login.csv"))
def test_login_validation(login_in_driver, usuario, password, debe_funcionar):
    logger.info("Completando con los datos de usuario")
    driver = login_in_driver
    
    LoginPage(driver).login_completo(usuario, password)

    if debe_funcionar:
        logger.info("Verificando redireccionamiento dentro de la página")
        assert "/inventory.html" in driver.current_url, "No se redirigió al inventario"
        logger.info("Test de login válido completado con éxito")
    else:
        mensaje_error = LoginPage(driver).obtener_error()
        assert "Epic sadface" in mensaje_error, "El mensaje de error no se está mostrando"
        logger.info("Test de login inválido completado con éxito")
