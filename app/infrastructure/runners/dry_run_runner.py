"""Runner para modo dry-run: valida sin generar trafico."""

from datetime import datetime

from app.application.interfaces.load_test_runner_interface import LoadTestRunnerInterface
from app.domain.entities.metric_result import MetricResult
from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.entities.test_result import TestResult
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class DryRunRunner(LoadTestRunnerInterface):
    """Ejecuta una simulacion sin trafico de red para validar configuracion."""

    def is_available(self) -> bool:
        """Siempre disponible."""
        return True

    def run(self, test_plan: TestPlan, target: Target) -> TestResult:
        """Simula una ejecucion retornando metricas de ejemplo.

        Args:
            test_plan: Plan de prueba.
            target: Target validado.

        Returns:
            TestResult simulado.
        """
        logger.info("Dry-run: simulando prueba para %s", target.name)

        metrics = [
            MetricResult(name="total_requests", value=0, observation="Dry-run: sin trafico generado"),
            MetricResult(name="successful_requests", value=0),
            MetricResult(name="failed_requests", value=0),
            MetricResult(name="error_rate", value=0.0),
            MetricResult(name="requests_per_second", value=0.0),
            MetricResult(name="average_latency_ms", value=0.0),
            MetricResult(name="min_latency_ms", value=0.0),
            MetricResult(name="max_latency_ms", value=0.0),
            MetricResult(name="p50_latency_ms", value=0.0),
            MetricResult(name="p90_latency_ms", value=0.0),
            MetricResult(name="p95_latency_ms", value=0.0),
            MetricResult(name="p99_latency_ms", value=0.0),
            MetricResult(name="http_2xx", value=0),
            MetricResult(name="http_3xx", value=0),
            MetricResult(name="http_4xx", value=0),
            MetricResult(name="http_5xx", value=0),
            MetricResult(name="start_time", value=0.0, observation=datetime.now().isoformat()),
            MetricResult(name="end_time", value=0.0, observation=datetime.now().isoformat()),
            MetricResult(name="duration", value=0.0, observation=test_plan.duration),
            MetricResult(name="tool_used", value=0.0, observation=test_plan.tool),
            MetricResult(name="target", value=0.0, observation=target.name),
            MetricResult(name="endpoint", value=0.0, observation=test_plan.endpoint),
        ]

        return TestResult(
            target=target.name,
            tool_used=test_plan.tool,
            mode="dry-run",
            metrics=metrics,
        )
