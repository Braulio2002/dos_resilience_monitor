"""Servicio de generacion de recomendaciones."""


from app.domain.entities.resilience_report import RecommendationItem
from app.domain.entities.security_finding import SecurityFinding
from app.domain.value_objects.finding_severity import FindingSeverity
from app.shared.constants import BASE_RECOMMENDATIONS
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class RecommendationService:
    """Genera recomendaciones practicas basadas en hallazgos y metricas."""

    def generate(self, findings: list[SecurityFinding]) -> list[RecommendationItem]:
        """Genera recomendaciones a partir de los hallazgos.

        Args:
            findings: Lista de hallazgos detectados.

        Returns:
            Lista de recomendaciones ordenadas por prioridad.
        """
        logger.info("Generando recomendaciones desde %d hallazgos", len(findings))
        recommendations: list[RecommendationItem] = []
        seen: set = set()

        for finding in findings:
            key = (finding.category, finding.severity)
            if key in seen:
                continue
            seen.add(key)

            rec = self._map_finding_to_recommendation(finding)
            recommendations.append(rec)

        # Siempre incluir recomendacion general si no hay hallazgos criticos
        if not any(r.priority == "CRITICAL" for r in recommendations):
            general = BASE_RECOMMENDATIONS["general"]
            recommendations.append(
                RecommendationItem(
                    priority=general["priority"],
                    area=general["area"],
                    recommendation=general["recommendation"],
                    expected_benefit=general["expected_benefit"],
                )
            )

        # Ordenar por severidad
        priority_order = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}
        recommendations.sort(key=lambda r: priority_order.get(r.priority, 99))

        logger.info("Recomendaciones generadas: %d", len(recommendations))
        return recommendations

    def _map_finding_to_recommendation(self, finding: SecurityFinding) -> RecommendationItem:
        """Mapea un hallazgo a una recomendacion concreta."""
        if finding.category == "Errores" and finding.severity == FindingSeverity.CRITICAL:
            data = BASE_RECOMMENDATIONS["high_error_rate"]
        elif finding.category == "Latencia":
            data = BASE_RECOMMENDATIONS["high_latency"]
        elif finding.category == "Disponibilidad":
            data = BASE_RECOMMENDATIONS["high_5xx"]
        elif finding.category == "Degradacion":
            data = BASE_RECOMMENDATIONS["degradation"]
        else:
            data = BASE_RECOMMENDATIONS["general"]

        return RecommendationItem(
            priority=data["priority"],
            area=data["area"],
            recommendation=finding.recommendation or data["recommendation"],
            expected_benefit=data["expected_benefit"],
        )
