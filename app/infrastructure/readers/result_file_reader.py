"""Lector de resultados previos para modo analisis."""

import json
from pathlib import Path
from typing import Any

from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class ResultFileReader:
    """Lee archivos de resultados previos generados por la herramienta."""

    def read_json(self, path: Path) -> dict[str, Any]:
        """Lee un archivo JSON de resultados.

        Args:
            path: Ruta al archivo.

        Returns:
            Diccionario con los datos.
        """
        logger.info("Leyendo resultados previos desde %s", path)
        if not path.exists():
            raise FileNotFoundError(f"Archivo de resultados no encontrado: {path}")

        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)

        logger.info("Resultados leidos correctamente")
        return data
