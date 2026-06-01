"""Tests unitarios para MetricsAnalyzerService."""


from app.application.services.metrics_analyzer_service import MetricsAnalyzerService
from app.domain.entities.metric_result import MetricResult
from app.domain.entities.test_plan import TestPlan, Thresholds
from app.domain.value_objects.finding_severity import FindingSeverity


class TestMetricsAnalyzerService:
    def setup_method(self):
        self.service = MetricsAnalyzerService()
        self.plan = TestPlan(
            tool="k6",
            target_name="API QA",
            vus=10,
            duration="1m",
            thresholds=Thresholds(p95_ms=500, error_rate_percent=1),
        )

    def test_no_findings_when_within_thresholds(self):
        metrics = [
            MetricResult(name="p95_latency_ms", value=400),
            MetricResult(name="error_rate", value=0.5),
        ]
        findings = self.service.analyze(metrics, self.plan)
        assert len(findings) == 0

    def test_finding_when_p95_exceeded(self):
        metrics = [
            MetricResult(name="p95_latency_ms", value=600),
            MetricResult(name="error_rate", value=0.5),
        ]
        findings = self.service.analyze(metrics, self.plan)
        assert any(f.category == "Latencia" for f in findings)

    def test_finding_when_error_rate_exceeded(self):
        metrics = [
            MetricResult(name="p95_latency_ms", value=400),
            MetricResult(name="error_rate", value=5.0),
        ]
        findings = self.service.analyze(metrics, self.plan)
        assert any(f.category == "Errores" for f in findings)

    def test_critical_finding_on_5xx(self):
        metrics = [
            MetricResult(name="http_5xx", value=10),
        ]
        findings = self.service.analyze(metrics, self.plan)
        assert any(f.severity == FindingSeverity.CRITICAL for f in findings)
