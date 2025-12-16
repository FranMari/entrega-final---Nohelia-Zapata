import logging
import pathlib

# Crear carpeta de logs
audit_dir = pathlib.Path("logs")
audit_dir.mkdir(parents=True, exist_ok=True)

# Archivo de log
log_file = audit_dir / "suite.log"

# Configuración del logger
logger = logging.getLogger("TalentoTech")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

def get_logger():
    """Devuelve el logger configurado."""
    return logger
