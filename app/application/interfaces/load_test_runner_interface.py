"""Interfaz para ejecutores de pruebas de carga."""

from abc import ABC, abstractmethod

from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.entities.test_result import TestResult


class LoadTestRunnerInterface(ABC):
    """Contrato para ejecutar pruebas de carga defensivas."""

    @abstractmethod
    def run(self, test_plan: TestPlan, target: Target) -> TestResult:
        """Ejecuta la prueba de carga segura.

        Args:
            test_plan: Configuracion del test.
            target: Target autorizado a probar.

        Returns:
            Resultado de la prueba.
        """
        raise NotImplementedError

    @abstractmethod
    def is_available(self) -> bool:
        """Verifica si la herramienta subyacente esta instalada.

        Returns:
            True si se puede ejecutar.
        """
        raise NotImplementedError
