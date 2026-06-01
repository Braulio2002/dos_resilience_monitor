"""Tests unitarios para RecommendationService."""

from app.application.services.recommendation_service import RecommendationService
from app.domain.entities.security_finding import SecurityFinding
from app.domain.value_objects.finding_severity import FindingSeverity


class TestRecommendationService:
    def setup_method(self):
        self.service = RecommendationService()

    def test_no_findings_returns_general_recommendation(self):
        recs = self.service.generate([])
        assert any(r.area == "DevSecOps" for r in recs)

    def test_high_latency_finding_maps_to_recommendation(self):
        findings = [
            SecurityFinding(
                category="Latencia",
                severity=FindingSeverity.HIGH,
                title="Alta latencia",
                description="p95 alto",
                recommendation="Revisar workers",
            )
        ]
        recs = self.service.generate(findings)
        assert any(r.area == "Servidor Web" for r in recs)

    def test_critical_error_finding_maps_to_recommendation(self):
        findings = [
            SecurityFinding(
                category="Errores",
                severity=FindingSeverity.CRITICAL,
                title="Error rate alto",
                description="Muchos errores",
                recommendation="Revisar logs",
            )
        ]
        recs = self.service.generate(findings)
        assert any(r.priority == "CRITICAL" for r in recs)
