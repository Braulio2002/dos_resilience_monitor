"""Lector de configuraciones en formato JSON."""

import json
from pathlib import Path
from typing import Any

from app.application.interfaces.config_reader_interface import ConfigReaderInterface
from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.exceptions.domain_exceptions import InvalidConfigurationError
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class JsonConfigReader(ConfigReaderInterface):
    """Implementacion de ConfigReaderInterface para archivos JSON."""

    def read_targets(self, path: str) -> list[Target]:
        """Lee targets.json y retorna lista de entidades Target.

        Args:
            path: Ruta al archivo JSON.

        Returns:
            Lista de Target validados.

        Raises:
            InvalidConfigurationError: Si el archivo no existe o es invalido.
        """
        logger.info("Leyendo targets desde %s", path)
        data = self._read_json(path)
        if not isinstance(data, list):
            raise InvalidConfigurationError(f"El archivo {path} debe contener una lista de targets.")

        targets: list[Target] = []
        for idx, item in enumerate(data):
            try:
                target = Target.model_validate(item)
                targets.append(target)
            except Exception as exc:
                logger.error("Error validando target en indice %d: %s", idx, exc)
                raise InvalidConfigurationError(f"Target invalido en indice {idx}: {exc}") from exc

        logger.info("Targets leidos correctamente: %d", len(targets))
        return targets

    def read_test_plan(self, path: str) -> TestPlan:
        """Lee test_plan.json y retorna TestPlan.

        Args:
            path: Ruta al archivo JSON.

        Returns:
            Entidad TestPlan validada.
        """
        logger.info("Leyendo test plan desde %s", path)
        data = self._read_json(path)
        if not isinstance(data, dict):
            raise InvalidConfigurationError(f"El archivo {path} debe contener un objeto JSON.")

        try:
            plan = TestPlan.model_validate(data)
        except Exception as exc:
            logger.error("Error validando test plan: %s", exc)
            raise InvalidConfigurationError(f"Test plan invalido: {exc}") from exc

        logger.info("Test plan leido correctamente: %s", plan.scenario_name)
        return plan

    def read_hardening_checklist(self, path: str) -> dict:
        """Lee hardening_checklist.json.

        Args:
            path: Ruta al archivo JSON.

        Returns:
            Diccionario con el checklist.
        """
        logger.info("Leyendo checklist desde %s", path)
        try:
            data = self._read_json(path)
        except InvalidConfigurationError:
            logger.warning("Checklist no encontrado, retornando vacio")
            return {}

        if not isinstance(data, dict):
            logger.warning("Checklist no es un diccionario, retornando vacio")
            return {}

        return data

    def _read_json(self, path: str) -> Any:
        """Lee un archivo JSON de forma segura."""
        file_path = Path(path)
        if not file_path.exists():
            raise InvalidConfigurationError(f"Archivo no encontrado: {path}")

        try:
            with file_path.open("r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError as exc:
            logger.error("JSON corrupto en %s: %s", path, exc)
            raise InvalidConfigurationError(f"JSON corrupto en {path}: {exc}") from exc
