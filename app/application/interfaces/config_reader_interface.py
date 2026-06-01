"""Interfaz para lectores de configuracion."""

from abc import ABC, abstractmethod

from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan


class ConfigReaderInterface(ABC):
    """Contrato para leer configuraciones de entrada."""

    @abstractmethod
    def read_targets(self, path: str) -> list[Target]:
        """Lee la lista de targets autorizados.

        Args:
            path: Ruta al archivo de targets.

        Returns:
            Lista de entidades Target.
        """
        raise NotImplementedError

    @abstractmethod
    def read_test_plan(self, path: str) -> TestPlan:
        """Lee el plan de prueba.

        Args:
            path: Ruta al archivo de test plan.

        Returns:
            Entidad TestPlan.
        """
        raise NotImplementedError

    @abstractmethod
    def read_hardening_checklist(self, path: str) -> dict:
        """Lee el checklist de hardening.

        Args:
            path: Ruta al archivo de checklist.

        Returns:
            Diccionario con el checklist.
        """
        raise NotImplementedError
