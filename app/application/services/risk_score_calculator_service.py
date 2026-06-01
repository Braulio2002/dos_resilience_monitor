"""Servicio para calcular el score de riesgo operativo."""


from app.domain.entities.metric_result import MetricResult
from app.domain.value_objects.risk_level import RiskLevel
from app.shared.constants import RISK_LEVELS, RISK_SCORE_THRESHOLDS
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class RiskScoreCalculatorService:
    """Calcula un score de riesgo operativo (0-100) basado en metricas."""

    def calculate(self, metrics: list[MetricResult]) -> tuple[int, RiskLevel]:
        """Calcula el score y nivel de riesgo.

        Args:
            metrics: Lista de metricas de la prueba.

        Returns:
            Tupla (score, risk_level).
        """
        logger.info("Calculando score de riesgo operativo")

        metrics_by_name = {m.name: m for m in metrics}
        score = 0

        # Error rate alto
        error_rate = metrics_by_name.get("error_rate")
        if error_rate:
            if error_rate.value > RISK_SCORE_THRESHOLDS["error_rate_high"]:
                score = max(score, 90)
            elif error_rate.value > RISK_SCORE_THRESHOLDS["error_rate_medium"]:
                score = max(score, 25)
            elif error_rate.value > RISK_SCORE_THRESHOLDS["error_rate_low"]:
                score = max(score, 10)

        # Latencia p95
        p95 = metrics_by_name.get("p95_latency_ms")
        if p95:
            if p95.value > RISK_SCORE_THRESHOLDS["p95_critical"]:
                score = max(score, 80)
            elif p95.value > RISK_SCORE_THRESHOLDS["p95_high"]:
                score = max(score, 50)
            elif p95.value > RISK_SCORE_THRESHOLDS["p95_medium"]:
                score = max(score, 25)

        # 5xx constantes
        http_5xx = metrics_by_name.get("http_5xx")
        total = metrics_by_name.get("total_requests")
        if http_5xx and total and total.value > 0:
            pct_5xx = (http_5xx.value / total.value) * 100
            if pct_5xx > 0:
                score = max(score, 85)

        # Degradacion por drop de RPS (simplificado: no tenemos baseline, pero si RPS bajo)
        rps = metrics_by_name.get("requests_per_second")
        if rps and rps.value < 1 and total and total.value > 10:
            score = max(score, 75)

        # Caída total: si el error rate es 100%
        if error_rate and error_rate.value >= 100:
            score = 100

        # Ajuste: comportamiento estable reduce score
        if score == 0 and total and total.value > 0:
            # Si hay requests y no hay problemas, score 0
            pass

        level = self._classify(score)
        logger.info("Score calculado: %d, Nivel: %s", score, level.value)
        return score, level

    def _classify(self, score: int) -> RiskLevel:
        """Clasifica el score en un nivel de riesgo."""
        for level_name, (low, high) in RISK_LEVELS.items():
            if low <= score <= high:
                return RiskLevel[level_name]
        return RiskLevel.CRITICAL
