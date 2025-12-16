import json
from pathlib import Path

def leer_json_productos(ruta_archivo):
    """Lee un archivo JSON y devuelve la lista de nombres de productos."""
    ruta = Path(ruta_archivo)

    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

    with ruta.open("r", encoding="utf-8") as archivo:
        try:
            productos = json.load(archivo)
        except json.JSONDecodeError as e:
            raise ValueError(f"Error al decodificar el JSON: {e}")

    if not isinstance(productos, list):
        raise ValueError("El archivo JSON debe contener una lista de productos")

    nombres = [producto.get("nombre", "").strip() for producto in productos if "nombre" in producto]
    return nombres
