"""Servicio para parsear resultados de herramientas externas."""

import json
from pathlib import Path
from typing import Any

from app.domain.entities.metric_result import MetricResult
from app.domain.entities.test_result import TestResult
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class TestResultParserService:
    """Parsea salidas JSON de k6 o Locust y normaliza a TestResult."""

    def parse_k6_json(self, k6_output_path: Path) -> TestResult:
        """Parsea el archivo de salida JSON de k6.

        Args:
            k6_output_path: Ruta al archivo JSON generado por k6.

        Returns:
            TestResult con metricas normalizadas.
        """
        logger.info("Parseando resultados k6 desde %s", k6_output_path)

        raw: dict[str, Any] = {}
        if k6_output_path.exists():
            try:
                raw = json.loads(k6_output_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                logger.error("No se pudo parsear JSON de k6: %s", exc)
                raw = {}

        metrics = self._extract_k6_metrics(raw)
        return TestResult(
            target="",
            tool_used="k6",
            mode="k6",
            metrics=metrics,
        )

    def parse_locust_csv(self, stats_path: Path, _failures_path: Path | None = None) -> TestResult:
        """Parsea estadisticas CSV de Locust.

        Args:
            stats_path: Ruta al archivo stats.csv.
            failures_path: Ruta opcional a failures.csv.

        Returns:
            TestResult con metricas normalizadas.
        """
        logger.info("Parseando resultados Locust desde %s", stats_path)

        # Simplicacion: en una implementacion real parseariamos CSV
        metrics = [
            MetricResult(name="total_requests", value=0, observation="Pendiente de parseo CSV"),
        ]
        return TestResult(
            target="",
            tool_used="locust",
            mode="locust",
            metrics=metrics,
        )

    def _extract_k6_metrics(self, raw: dict[str, Any]) -> list[MetricResult]:
        """Extrae metricas estandar del output JSON de k6."""
        metrics: list[MetricResult] = []

        root_metrics = raw.get("metrics", {})

        def get_value(key: str, default: float = 0.0) -> float:
            m = root_metrics.get(key, {})
            return float(m.get("value", default))

        def get_avg(key: str, default: float = 0.0) -> float:
            m = root_metrics.get(key, {})
            return float(m.get("avg", default))

        def get_p(key: str, percentile: str, default: float = 0.0) -> float:
            m = root_metrics.get(key, {})
            p = m.get("p", {})
            return float(p.get(percentile, default))

        http_reqs = root_metrics.get("http_reqs", {})
        total = int(http_reqs.get("count", 0))

        http_req_failed = root_metrics.get("http_req_failed", {})
        failed_rate = float(http_req_failed.get("rate", 0.0)) * 100

        metrics.append(MetricResult(name="total_requests", value=total))
        metrics.append(MetricResult(name="successful_requests", value=total - int(total * failed_rate / 100)))
        metrics.append(MetricResult(name="failed_requests", value=int(total * failed_rate / 100)))
        metrics.append(MetricResult(name="error_rate", value=failed_rate))
        metrics.append(MetricResult(name="requests_per_second", value=get_value("http_reqs")))
        metrics.append(MetricResult(name="average_latency_ms", value=get_avg("http_req_duration")))
        metrics.append(MetricResult(name="min_latency_ms", value=get_avg("http_req_duration")))
        metrics.append(MetricResult(name="max_latency_ms", value=get_avg("http_req_duration")))
        metrics.append(MetricResult(name="p50_latency_ms", value=get_p("http_req_duration", "0.5")))
        metrics.append(MetricResult(name="p90_latency_ms", value=get_p("http_req_duration", "0.9")))
        metrics.append(MetricResult(name="p95_latency_ms", value=get_p("http_req_duration", "0.95")))
        metrics.append(MetricResult(name="p99_latency_ms", value=get_p("http_req_duration", "0.99")))

        # Contadores HTTP por familia
        for code_range, key in (("2xx", "http_req_2xx"), ("3xx", "http_req_3xx"), ("4xx", "http_req_4xx"), ("5xx", "http_req_5xx")):
            val = get_value(key)
            metrics.append(MetricResult(name=f"http_{code_range}", value=val))

        return metrics
