import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pathlib
import time

# Carpeta para guardar capturas de pantalla
target = pathlib.Path("reports/screens")
target.mkdir(parents=True, exist_ok=True)

@pytest.fixture
def driver():
    """Inicializa el WebDriver en modo incógnito y lo cierra al finalizar."""
    options = Options()
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def login_in_driver(driver):
    """Ejemplo de fixture que abre la página de login."""
    from pages.login_page import LoginPage
    LoginPage(driver).abrir_pagina()
    return driver

@pytest.fixture
def url_base():
    """URL base de la API ReqRes."""
    return "https://reqres.in/api/users"

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura pantalla si un test falla."""
    outcome = yield
    report = outcome.get_result()

    if report.when in ("setup", "call") and report.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            try:
                timestamp_unix = int(time.time())
                file_name = target / f"{report.when}_{item.name}_{timestamp_unix}.png"
                driver.save_screenshot(str(file_name))
            except Exception as e:
                print(f"Error al guardar screenshot: {e}")

