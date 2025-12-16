import pytest
import pathlib

def main():
    """Ejecuta todos los tests y genera el reporte HTML."""
    reports_dir = pathlib.Path("reports")
    logs_dir = pathlib.Path("logs")
    reports_dir.mkdir(parents=True, exist_ok=True)
    logs_dir.mkdir(parents=True, exist_ok=True)

    pytest_args = [
        "--html=reports/reporte.html",
        "--self-contained-html",
        "--log-file=logs/test.log"
    ]
    pytest.main(pytest_args)

if __name__ == "__main__":
    main()
