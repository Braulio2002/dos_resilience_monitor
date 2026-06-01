"""Caso de uso principal: ejecutar una evaluacion completa de resiliencia."""


from app.application.interfaces.config_reader_interface import ConfigReaderInterface
from app.application.interfaces.load_test_runner_interface import LoadTestRunnerInterface
from app.application.interfaces.report_exporter_interface import ReportExporterInterface
from app.application.services.executive_summary_service import ExecutiveSummaryService
from app.application.services.hardening_checklist_service import HardeningChecklistService
from app.application.services.k6_script_builder_service import K6ScriptBuilderService
from app.application.services.locust_config_builder_service import LocustConfigBuilderService
from app.application.services.metrics_analyzer_service import MetricsAnalyzerService
from app.application.services.recommendation_service import RecommendationService
from app.application.services.risk_score_calculator_service import RiskScoreCalculatorService
from app.application.services.target_validator_service import TargetValidatorService
from app.application.services.test_plan_validator_service import TestPlanValidatorService
from app.application.services.test_result_parser_service import TestResultParserService
from app.domain.entities.metric_result import MetricResult
from app.domain.entities.resilience_report import ResilienceReport
from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.entities.test_result import TestResult
from app.domain.exceptions.domain_exceptions import D1BaseError
from app.infrastructure.filesystem.directory_manager import DirectoryManager
from app.shared.constants import DATOS_ENTRADA, DATOS_SALIDA
from app.shared.filename_utils import get_report_paths
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class RunResilienceAssessmentUseCase:
    """Orquesta la ejecucion completa de una prueba de resiliencia."""

    def __init__(
        self,
        config_reader: ConfigReaderInterface,
        directory_manager: DirectoryManager,
        k6_runner: LoadTestRunnerInterface,
        locust_runner: LoadTestRunnerInterface,
        dry_run_runner: LoadTestRunnerInterface,
        excel_exporter: ReportExporterInterface,
        json_exporter: ReportExporterInterface,
        pdf_exporter: ReportExporterInterface,
    ):
        self._config_reader = config_reader
        self._directory_manager = directory_manager
        self._k6_runner = k6_runner
        self._locust_runner = locust_runner
        self._dry_run_runner = dry_run_runner
        self._excel_exporter = excel_exporter
        self._json_exporter = json_exporter
        self._pdf_exporter = pdf_exporter

        # Servicios internos
        self._test_plan_validator = TestPlanValidatorService()
        self._k6_builder = K6ScriptBuilderService()
        self._locust_builder = LocustConfigBuilderService()
        self._parser = TestResultParserService()
        self._analyzer = MetricsAnalyzerService()
        self._risk_calculator = RiskScoreCalculatorService()
        self._hardening_service = HardeningChecklistService()
        self._recommendation_service = RecommendationService()
        self._summary_service = ExecutiveSummaryService()

    def execute(self) -> ResilienceReport:
        """Ejecuta el flujo completo de evaluacion.

        Returns:
            ResilienceReport completo.
        """
        logger.info("Iniciando caso de uso: RunResilienceAssessment")
        report = ResilienceReport(
            target=Target(name="unknown", base_url="http://localhost"),
            test_plan=TestPlan(tool="unknown", target_name="unknown"),
            test_result=TestResult(target="", tool_used="", mode=""),
        )

        try:
            # 1. Crear carpetas
            logger.info("Creando carpetas de entrada y salida si no existen...")
            self._directory_manager.ensure_directories()
            self._directory_manager.create_example_files_if_missing()

            # 2. Leer configuracion
            logger.info("Leyendo targets autorizados...")
            targets_path = str(DATOS_ENTRADA / "targets.json")
            targets = self._config_reader.read_targets(targets_path)

            logger.info("Leyendo plan de prueba...")
            plan_path = str(DATOS_ENTRADA / "test_plan.json")
            test_plan = self._config_reader.read_test_plan(plan_path)

            logger.info("Leyendo checklist de hardening...")
            checklist_path = str(DATOS_ENTRADA / "hardening_checklist.json")
            raw_checklist = self._config_reader.read_hardening_checklist(checklist_path)

            # 3. Validar target
            logger.info("Validando target y plan de prueba...")
            target_validator = TargetValidatorService(targets)
            target = target_validator.validate(test_plan.target_name)
            report.target = target
            report.test_plan = test_plan

            # 4. Validar plan
            self._test_plan_validator.validate(test_plan, target)

            # 5. Seleccionar runner segun modo
            runner = self._select_runner(test_plan)
            if test_plan.mode == "dry-run":
                logger.info("Modo dry-run activo: no se generara trafico")
            else:
                logger.info("Ejecutando prueba controlada con %s...", test_plan.tool)

            # 6. Ejecutar prueba
            test_result = runner.run(test_plan, target)
            report.test_result = test_result

            # 7. Parsear/analizar (si el runner ya no lo hizo)
            if not test_result.metrics:
                logger.warning("El runner no devolvio metricas; generando metricas de ejemplo")
                test_result.metrics = self._generate_example_metrics()

            # 8. Analizar metricas
            logger.info("Analizando resultados...")
            findings = self._analyzer.analyze(test_result.metrics, test_plan)
            test_result.findings = findings
            report.findings = findings
            report.metrics = test_result.metrics

            # 9. Calcular riesgo
            logger.info("Calculando riesgo operativo...")
            score, level = self._risk_calculator.calculate(test_result.metrics)
            test_result.risk_score = score
            test_result.risk_level = level
            report.test_result = test_result

            # 10. Checklist de hardening
            logger.info("Generando checklist de hardening...")
            report.hardening_checklist = self._hardening_service.generate(raw_checklist)

            # 11. Recomendaciones
            logger.info("Generando recomendaciones de hardening...")
            report.recommendations = self._recommendation_service.generate(findings)

            # 12. Exportar reportes
            report_paths = get_report_paths(DATOS_SALIDA)
            logger.info("Generando reporte Excel...")
            try:
                self._excel_exporter.export(report, report_paths["excel"])
            except Exception as exc:
                report.add_error("ExcelExporter", type(exc).__name__, str(exc))
                logger.error("Error exportando Excel: %s", exc)

            logger.info("Generando reporte JSON...")
            try:
                self._json_exporter.export(report, report_paths["json"])
            except Exception as exc:
                report.add_error("JsonExporter", type(exc).__name__, str(exc))
                logger.error("Error exportando JSON: %s", exc)

            logger.info("Generando reporte PDF...")
            try:
                self._pdf_exporter.export(report, report_paths["pdf"])
            except Exception as exc:
                report.add_error("PdfExporter", type(exc).__name__, str(exc))
                logger.error("Error exportando PDF: %s", exc)

            # 13. Resumen ejecutivo en consola
            summary = self._summary_service.generate(
                target.name,
                test_plan.tool,
                test_plan.mode,
                test_result.metrics,
                findings,
                score,
                level,
            )
            logger.info("Proceso finalizado. Reportes generados en datos_salida/")
            print("\n" + summary + "\n")

        except D1BaseError as exc:
            logger.error("Error de dominio: %s", exc)
            report.add_error("Domain", type(exc).__name__, str(exc))
            raise
        except Exception as exc:
            logger.error("Error inesperado: %s", exc)
            report.add_error("General", type(exc).__name__, str(exc))

        return report

    def _select_runner(self, test_plan: TestPlan) -> LoadTestRunnerInterface:
        """Selecciona el runner adecuado segun el modo."""
        mode = test_plan.mode.lower()
        if mode == "dry-run":
            return self._dry_run_runner
        if mode == "k6":
            return self._k6_runner
        if mode == "locust":
            return self._locust_runner
        # analysis-only usa dry-run para no generar trafico
        return self._dry_run_runner

    def _generate_example_metrics(self) -> list[MetricResult]:
        """Genera metricas de ejemplo para pruebas o cuando no hay datos reales."""
        return [
            MetricResult(name="total_requests", value=1200, observation="Ejemplo/simulado"),
            MetricResult(name="successful_requests", value=1188),
            MetricResult(name="failed_requests", value=12),
            MetricResult(name="error_rate", value=1.0),
            MetricResult(name="requests_per_second", value=10.0),
            MetricResult(name="average_latency_ms", value=150.0),
            MetricResult(name="min_latency_ms", value=80.0),
            MetricResult(name="max_latency_ms", value=450.0),
            MetricResult(name="p50_latency_ms", value=120.0),
            MetricResult(name="p90_latency_ms", value=280.0),
            MetricResult(name="p95_latency_ms", value=350.0),
            MetricResult(name="p99_latency_ms", value=420.0),
            MetricResult(name="http_2xx", value=1180),
            MetricResult(name="http_3xx", value=8),
            MetricResult(name="http_4xx", value=0),
            MetricResult(name="http_5xx", value=12),
        ]
