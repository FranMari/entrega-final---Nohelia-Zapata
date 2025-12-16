import requests
import pytest
import requests_mock
from utils.logger import logger

def test_get_user(url_base):
    """Valida que se pueda obtener un usuario existente (mockeado)."""
    with requests_mock.Mocker() as m:
        m.get(f"{url_base}/2", status_code=200, json={"data": {"id": 2}})
        response = requests.get(f"{url_base}/2")

        logger.info(f"Status code: {response.status_code}")
        assert response.status_code == 200, "El código de respuesta no es 200"
        assert response.json()["data"]["id"] == 2, "El id del usuario no coincide"

def test_create_user(url_base):
    """Valida que se pueda crear un usuario (mockeado)."""
    payload = {"name": "Nohelia", "job": "Estudiante"}
    with requests_mock.Mocker() as m:
        m.post(url_base, status_code=201, json=payload)
        response = requests.post(url_base, json=payload)

        logger.info(f"Status code: {response.status_code}")
        assert response.status_code == 201, "El código de respuesta no es 201"
        assert response.json()["name"] == payload["name"], "El nombre en la respuesta no coincide"

def test_delete_user(url_base):
    """Valida que se pueda eliminar un usuario (mockeado)."""
    with requests_mock.Mocker() as m:
        m.delete(f"{url_base}/2", status_code=204)
        response = requests.delete(f"{url_base}/2")

        logger.info(f"Status code: {response.status_code}")
        assert response.status_code == 204, "El código de respuesta no es 204"


