"""Utilidades para generar nombres de archivo unicos."""

from pathlib import Path

from app.shared.constants import REPORT_BASENAME, REPORT_EXTENSIONS


def generate_unique_filename(directory: Path, basename: str, extension: str) -> Path:
    """Genera un nombre de archivo unico en el directorio dado.

    Si el archivo ya existe, genera secuencias: _1, _2, etc.

    Args:
        directory: Directorio de salida.
        basename: Nombre base del archivo.
        extension: Extension incluyendo el punto.

    Returns:
        Path completo del archivo unico.
    """
    candidate = directory / f"{basename}{extension}"
    if not candidate.exists():
        return candidate

    counter = 1
    while True:
        candidate = directory / f"{basename}_{counter}{extension}"
        if not candidate.exists():
            return candidate
        counter += 1


def get_report_paths(output_dir: Path) -> dict[str, Path]:
    """Genera rutas unicas para los tres formatos de reporte.

    Args:
        output_dir: Directorio donde se guardaran los reportes.

    Returns:
        Diccionario con claves 'excel', 'json', 'pdf' y sus rutas.
    """
    return {
        "excel": generate_unique_filename(output_dir, REPORT_BASENAME, REPORT_EXTENSIONS["excel"]),
        "json": generate_unique_filename(output_dir, REPORT_BASENAME, REPORT_EXTENSIONS["json"]),
        "pdf": generate_unique_filename(output_dir, REPORT_BASENAME, REPORT_EXTENSIONS["pdf"]),
    }
