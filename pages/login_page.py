from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    # URL
    URL = "https://www.saucedemo.com/"

    # Selectores
    _USER_INPUT = (By.ID, "user-name")
    _PASS_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message-container h3")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir_pagina(self):
        """Abre la página de login."""
        self.driver.get(self.URL)
        return self

    def completar_user(self, usuario):
        """Completa el campo de usuario."""
        campo = self.wait.until(EC.visibility_of_element_located(self._USER_INPUT))
        campo.clear()
        campo.send_keys(usuario)
        return self

    def completar_pass(self, password):
        """Completa el campo de contraseña."""
        campo = self.wait.until(EC.visibility_of_element_located(self._PASS_INPUT))
        campo.clear()
        campo.send_keys(password)
        return self

    def hacer_click_button(self):
        """Hace clic en el botón de login."""
        self.wait.until(EC.element_to_be_clickable(self._LOGIN_BUTTON)).click()
        return self

    def login_completo(self, usuario, password):
        """Realiza el login completo con usuario y contraseña."""
        self.completar_user(usuario)
        self.completar_pass(password)
        self.hacer_click_button()
        return self

    def obtener_error(self):
        """Obtiene el mensaje de error en caso de login inválido."""
        div_error = self.wait.until(EC.visibility_of_element_located(self._ERROR_MESSAGE))
        return div_error.text
