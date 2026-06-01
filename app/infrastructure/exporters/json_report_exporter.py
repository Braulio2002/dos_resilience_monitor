"""Exportador de reportes a JSON."""

import json
from pathlib import Path

from app.application.interfaces.report_exporter_interface import ReportExporterInterface
from app.domain.entities.resilience_report import ResilienceReport
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class JsonReportExporter(ReportExporterInterface):
    """Exporta el reporte completo a un archivo JSON estructurado."""

    def export(self, report: ResilienceReport, output_path: Path) -> Path:
        """Genera el archivo JSON.

        Args:
            report: Reporte completo.
            output_path: Ruta de salida.

        Returns:
            Path del archivo generado.
        """
        logger.info("Exportando reporte JSON a %s", output_path)

        data = report.model_dump(mode="json")
        output_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

        logger.info("JSON generado correctamente: %s", output_path)
        return output_path
