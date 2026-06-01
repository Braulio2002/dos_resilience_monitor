"""Exportador de reportes a PDF ejecutivo."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.application.interfaces.report_exporter_interface import ReportExporterInterface
from app.domain.entities.resilience_report import ResilienceReport
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class PdfReportExporter(ReportExporterInterface):
    """Genera un PDF ejecutivo profesional con el reporte de resiliencia."""

    def export(self, report: ResilienceReport, output_path: Path) -> Path:
        """Genera el archivo PDF.

        Args:
            report: Reporte completo.
            output_path: Ruta de salida.

        Returns:
            Path del archivo generado.
        """
        logger.info("Exportando reporte PDF a %s", output_path)

        doc = SimpleDocTemplate(
            str(output_path),
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18,
        )

        styles = getSampleStyleSheet()
        story = []

        # Titulo
        title_style = ParagraphStyle(
            "CustomTitle",
            parent=styles["Heading1"],
            fontSize=24,
            textColor=colors.HexColor("#1a237e"),
            spaceAfter=30,
            alignment=1,  # center
        )
        story.append(Paragraph("D1 Resilience Monitor - Reporte Ejecutivo", title_style))
        story.append(Spacer(1, 0.2 * inch))

        # Metadata
        story.append(Paragraph(f"<b>Target:</b> {report.target.name}", styles["Normal"]))
        story.append(Paragraph(f"<b>Entorno:</b> {report.target.environment}", styles["Normal"]))
        story.append(Paragraph(f"<b>Herramienta:</b> {report.test_plan.tool}", styles["Normal"]))
        story.append(Paragraph(f"<b>Modo:</b> {report.test_plan.mode}", styles["Normal"]))
        story.append(Paragraph(f"<b>Fecha:</b> {report.generated_at.strftime('%Y-%m-%d %H:%M:%S')}", styles["Normal"]))
        story.append(Spacer(1, 0.2 * inch))

        # Score
        score_color = self._score_color(report.test_result.risk_score)
        story.append(Paragraph(
            f"<b>Score de Riesgo:</b> <font color='{score_color}'>{report.test_result.risk_score}/100 ({report.test_result.risk_level.value})</font>",
            styles["Normal"],
        ))
        story.append(Spacer(1, 0.3 * inch))

        # Metricas principales
        story.append(Paragraph("Metricas Principales", styles["Heading2"]))
        metric_data = [["Metrica", "Valor"]]
        for m in report.metrics[:10]:
            metric_data.append([m.name, str(m.value)])
        story.append(self._build_table(metric_data, [3 * inch, 2 * inch]))
        story.append(Spacer(1, 0.2 * inch))

        # Hallazgos
        if report.findings:
            story.append(PageBreak())
            story.append(Paragraph("Hallazgos", styles["Heading2"]))
            finding_data = [["Severidad", "Titulo", "Categoria"]]
            for f in report.findings:
                finding_data.append([f.severity.value, f.title, f.category])
            story.append(self._build_table(finding_data, [1.5 * inch, 3 * inch, 1.5 * inch]))
            story.append(Spacer(1, 0.2 * inch))

        # Recomendaciones
        if report.recommendations:
            story.append(Paragraph("Recomendaciones", styles["Heading2"]))
            rec_data = [["Prioridad", "Area", "Recomendacion"]]
            for r in report.recommendations[:10]:
                rec_data.append([r.priority, r.area, r.recommendation])
            story.append(self._build_table(rec_data, [1.2 * inch, 1.8 * inch, 3 * inch]))

        # Disclaimer
        story.append(Spacer(1, 0.3 * inch))
        disclaimer_style = ParagraphStyle(
            "Disclaimer",
            parent=styles["Normal"],
            fontSize=8,
            textColor=colors.grey,
            alignment=1,
        )
        story.append(Paragraph(report.metadata.disclaimer, disclaimer_style))

        doc.build(story)
        logger.info("PDF generado correctamente: %s", output_path)
        return output_path

    def _build_table(self, data, col_widths):
        """Construye una tabla formateada."""
        table = Table(data, colWidths=col_widths, repeatRows=1)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#366092")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 10),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
            ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f2f2f2")),
            ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ]))
        return table

    def _score_color(self, score: int) -> str:
        """Retorna un color hexadecimal segun el score."""
        if score <= 20:
            return "green"
        if score <= 50:
            return "orange"
        if score <= 75:
            return "darkorange"
        return "red"
