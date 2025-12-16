import pytest
from pages.login_page import LoginPage
from faker import Faker

# Inicializamos Faker
fake = Faker()

@pytest.mark.parametrize("usuario,password,debe_funcionar", [
    (fake.user_name(), fake.password(length=8, special_chars=True, upper_case=True, lower_case=True, digits=True), False),
    (fake.user_name(), fake.password(), False),
])
def test_login_faker(login_in_driver, usuario, password, debe_funcionar):
    driver = login_in_driver
    LoginPage(driver).login_completo(usuario, password)

    if debe_funcionar:
        assert "/inventory.html" in driver.current_url, "No se redirigió al inventario"
    else:
        mensaje_error = LoginPage(driver).obtener_error()
        assert "Epic sadface" in mensaje_error, "El mensaje de error no se está mostrando"
