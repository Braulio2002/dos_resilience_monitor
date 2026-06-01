"""Tests de integracion para el flujo completo de evaluacion."""



from app.application.use_cases.run_resilience_assessment_use_case import (
    RunResilienceAssessmentUseCase,
)
from app.infrastructure.exporters.excel_report_exporter import ExcelReportExporter
from app.infrastructure.exporters.json_report_exporter import JsonReportExporter
from app.infrastructure.exporters.pdf_report_exporter import PdfReportExporter
from app.infrastructure.filesystem.directory_manager import DirectoryManager
from app.infrastructure.readers.json_config_reader import JsonConfigReader
from app.infrastructure.runners.dry_run_runner import DryRunRunner
from app.infrastructure.runners.k6_runner import K6Runner
from app.infrastructure.runners.locust_runner import LocustRunner
from app.shared.constants import DATOS_ENTRADA, DATOS_SALIDA


class TestResilienceAssessmentFlow:
    def setup_method(self):
        self.uc = RunResilienceAssessmentUseCase(
            config_reader=JsonConfigReader(),
            directory_manager=DirectoryManager(DATOS_ENTRADA, DATOS_SALIDA),
            k6_runner=K6Runner(dry_run_fallback=True),
            locust_runner=LocustRunner(dry_run_fallback=True),
            dry_run_runner=DryRunRunner(),
            excel_exporter=ExcelReportExporter(),
            json_exporter=JsonReportExporter(),
            pdf_exporter=PdfReportExporter(),
        )

    def test_directories_created(self):
        assert DATOS_ENTRADA.exists()
        assert DATOS_SALIDA.exists()

    def test_example_files_created(self):
        assert (DATOS_ENTRADA / "targets.json").exists()
        assert (DATOS_ENTRADA / "test_plan.json").exists()
        assert (DATOS_ENTRADA / "hardening_checklist.json").exists()

    def test_dry_run_executes_without_traffic(self):
        report = self.uc.execute()
        assert report.test_plan.mode == "dry-run"
        assert report.test_result.mode == "dry-run"
        # En dry-run no se generan requests reales
        total = next((m for m in report.metrics if m.name == "total_requests"), None)
        assert total is not None
        assert total.value == 0

    def test_report_files_generated(self):
        # Limpiar archivos previos para el test
        for ext in [".xlsx", ".json", ".pdf"]:
            for f in DATOS_SALIDA.glob(f"dos_resilience_report*{ext}"):
                f.unlink()

        self.uc.execute()

        # Verificar que se generaron archivos en datos_salida
        xlsx_files = list(DATOS_SALIDA.glob("*.xlsx"))
        json_files = list(DATOS_SALIDA.glob("*.json"))
        pdf_files = list(DATOS_SALIDA.glob("*.pdf"))

        assert len(xlsx_files) > 0, "No se genero reporte Excel"
        assert len(json_files) > 0, "No se genero reporte JSON"
        assert len(pdf_files) > 0, "No se genero reporte PDF"
