import pytest
import pathlib

def main():
    """Ejecuta todos los tests y genera el reporte HTML."""
    reports_dir = pathlib.Path("reports")
    reports_dir.mkdir(parents=True, exist_ok=True)

    pytest_args = [
        "--html=reports/reporte.html",
        "--self-contained-html"
    ]
    pytest.main(pytest_args)

if __name__ == "__main__":
    main()
