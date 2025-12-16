import csv
import pathlib

def leer_csv_login(ruta_archivo):
    """Lee un archivo CSV con credenciales y devuelve una lista de tuplas (usuario, password, debe_funcionar)."""
    ruta = pathlib.Path(ruta_archivo)

    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

    datos = []
    with ruta.open(newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        # Validar que las columnas necesarias estén presentes
        columnas_requeridas = {"usuario", "password", "debe_funcionar"}
        if not columnas_requeridas.issubset(lector.fieldnames):
            raise ValueError(f"El archivo CSV debe contener las columnas: {columnas_requeridas}")

        for fila in lector:
            usuario = fila["usuario"].strip()
            password = fila["password"].strip()
            debe_funcionar = fila["debe_funcionar"].lower().strip() == "true"
            datos.append((usuario, password, debe_funcionar))

    return datos
