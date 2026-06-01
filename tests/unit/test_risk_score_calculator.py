"""Tests unitarios para RiskScoreCalculatorService."""


from app.application.services.risk_score_calculator_service import RiskScoreCalculatorService
from app.domain.entities.metric_result import MetricResult
from app.domain.value_objects.risk_level import RiskLevel


class TestRiskScoreCalculatorService:
    def setup_method(self):
        self.service = RiskScoreCalculatorService()

    def test_stable_behavior_score_zero(self):
        metrics = [
            MetricResult(name="total_requests", value=1000),
            MetricResult(name="error_rate", value=0.0),
            MetricResult(name="p95_latency_ms", value=100),
            MetricResult(name="http_5xx", value=0),
        ]
        score, level = self.service.calculate(metrics)
        assert score == 0
        assert level == RiskLevel.LOW

    def test_high_error_rate_score(self):
        metrics = [
            MetricResult(name="total_requests", value=1000),
            MetricResult(name="error_rate", value=25.0),
        ]
        score, level = self.service.calculate(metrics)
        assert score >= 90
        assert level == RiskLevel.CRITICAL

    def test_high_latency_score(self):
        metrics = [
            MetricResult(name="total_requests", value=1000),
            MetricResult(name="error_rate", value=0.0),
            MetricResult(name="p95_latency_ms", value=3500),
        ]
        score, level = self.service.calculate(metrics)
        assert score >= 80
        assert level == RiskLevel.CRITICAL

    def test_5xx_detected_score(self):
        metrics = [
            MetricResult(name="total_requests", value=1000),
            MetricResult(name="http_5xx", value=10),
        ]
        score, level = self.service.calculate(metrics)
        assert score >= 85

    def test_medium_latency_score(self):
        metrics = [
            MetricResult(name="total_requests", value=1000),
            MetricResult(name="p95_latency_ms", value=1000),
        ]
        score, level = self.service.calculate(metrics)
        assert score == 25
        assert level == RiskLevel.MEDIUM
