"""Exportador de reportes a Excel (.xlsx)."""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

from app.application.interfaces.report_exporter_interface import ReportExporterInterface
from app.domain.entities.resilience_report import ResilienceReport
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class ExcelReportExporter(ReportExporterInterface):
    """Exporta el reporte completo a un archivo Excel con multiples hojas."""

    def export(self, report: ResilienceReport, output_path: Path) -> Path:
        """Genera el archivo Excel.

        Args:
            report: Reporte completo.
            output_path: Ruta de salida.

        Returns:
            Path del archivo generado.
        """
        logger.info("Exportando reporte Excel a %s", output_path)

        wb = Workbook()
        # Eliminar hoja por defecto
        wb.remove(wb.active)

        # Hoja 1: Resumen
        self._create_summary_sheet(wb, report)
        # Hoja 2: Metricas
        self._create_metrics_sheet(wb, report)
        # Hoja 3: Hallazgos
        self._create_findings_sheet(wb, report)
        # Hoja 4: Hardening Checklist
        self._create_checklist_sheet(wb, report)
        # Hoja 5: Recomendaciones
        self._create_recommendations_sheet(wb, report)
        # Hoja 6: Errores
        self._create_errors_sheet(wb, report)

        wb.save(str(output_path))
        logger.info("Excel generado correctamente: %s", output_path)
        return output_path

    def _create_summary_sheet(self, wb: Workbook, report: ResilienceReport) -> None:
        ws = wb.create_sheet("Resumen")
        headers = [
            "target", "environment", "tool_used", "mode", "total_requests",
            "error_rate", "p95_latency_ms", "risk_score", "risk_level",
            "result_status", "fecha_analisis",
        ]
        ws.append(headers)

        tr = report.test_result
        metrics = {m.name: m for m in report.metrics}
        total = metrics.get("total_requests", type("M", (), {"value": 0})())
        error_rate = metrics.get("error_rate", type("M", (), {"value": 0})())
        p95 = metrics.get("p95_latency_ms", type("M", (), {"value": 0})())

        ws.append([
            report.target.name,
            report.target.environment,
            tr.tool_used,
            tr.mode,
            total.value,
            f"{error_rate.value:.2f}",
            f"{p95.value:.2f}",
            tr.risk_score,
            tr.risk_level.value,
            "COMPLETADO" if not report.errors else "CON_ERRORES",
            report.generated_at.strftime("%Y-%m-%d %H:%M:%S"),
        ])

        self._style_header(ws[1])

    def _create_metrics_sheet(self, wb: Workbook, report: ResilienceReport) -> None:
        ws = wb.create_sheet("Metricas")
        ws.append(["metric_name", "value", "threshold", "status", "observation"])
        for m in report.metrics:
            ws.append([m.name, m.value, m.threshold or "", m.status, m.observation])
        self._style_header(ws[1])

    def _create_findings_sheet(self, wb: Workbook, report: ResilienceReport) -> None:
        ws = wb.create_sheet("Hallazgos")
        ws.append(["category", "severity", "title", "description", "evidence", "impact", "recommendation"])
        for f in report.findings:
            ws.append([f.category, f.severity.value, f.title, f.description, f.evidence, f.impact, f.recommendation])
        self._style_header(ws[1])

    def _create_checklist_sheet(self, wb: Workbook, report: ResilienceReport) -> None:
        ws = wb.create_sheet("Hardening Checklist")
        ws.append(["area", "control", "expected_value", "current_value", "status", "recommendation"])
        for item in report.hardening_checklist:
            ws.append([item.area, item.control, item.expected_value, item.current_value, item.status, item.recommendation])
        self._style_header(ws[1])

    def _create_recommendations_sheet(self, wb: Workbook, report: ResilienceReport) -> None:
        ws = wb.create_sheet("Recomendaciones")
        ws.append(["priority", "area", "recommendation", "expected_benefit"])
        for r in report.recommendations:
            ws.append([r.priority, r.area, r.recommendation, r.expected_benefit])
        self._style_header(ws[1])

    def _create_errors_sheet(self, wb: Workbook, report: ResilienceReport) -> None:
        ws = wb.create_sheet("Errores")
        ws.append(["module", "error_type", "error_message", "fecha"])
        for e in report.errors:
            ws.append([e.module, e.error_type, e.error_message, e.timestamp.strftime("%Y-%m-%d %H:%M:%S")])
        self._style_header(ws[1])

    def _style_header(self, row) -> None:
        """Aplica estilo a la fila de encabezados."""
        fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        font = Font(color="FFFFFF", bold=True)
        for cell in row:
            cell.fill = fill
            cell.font = font
            cell.alignment = Alignment(horizontal="center", vertical="center")
