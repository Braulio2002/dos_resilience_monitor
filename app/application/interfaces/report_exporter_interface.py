"""Interfaz para exportadores de reportes."""

from abc import ABC, abstractmethod
from pathlib import Path

from app.domain.entities.resilience_report import ResilienceReport


class ReportExporterInterface(ABC):
    """Contrato para exportar reportes a diferentes formatos."""

    @abstractmethod
    def export(self, report: ResilienceReport, output_path: Path) -> Path:
        """Exporta el reporte al formato concreto.

        Args:
            report: Reporte completo a exportar.
            output_path: Ruta de salida deseada.

        Returns:
            Path final del archivo generado.
        """
        raise NotImplementedError
