"""Servicio de analisis de metricas contra umbrales."""


from app.domain.entities.metric_result import MetricResult
from app.domain.entities.security_finding import SecurityFinding
from app.domain.entities.test_plan import TestPlan
from app.domain.value_objects.finding_severity import FindingSeverity
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class MetricsAnalyzerService:
    """Evalua metricas recolectadas, detecta degradacion y genera hallazgos."""

    def analyze(self, metrics: list[MetricResult], test_plan: TestPlan) -> list[SecurityFinding]:
        """Analiza metricas y genera hallazgos de seguridad/rendimiento.

        Args:
            metrics: Lista de metricas obtenidas.
            test_plan: Plan de prueba con thresholds.

        Returns:
            Lista de hallazgos detectados.
        """
        logger.info("Analizando %d metricas contra umbrales", len(metrics))
        findings: list[SecurityFinding] = []

        metrics_by_name = {m.name: m for m in metrics}

        # Analizar p95 vs umbral
        p95 = metrics_by_name.get("p95_latency_ms")
        if p95:
            if p95.value > test_plan.thresholds.p95_ms:
                findings.append(
                    SecurityFinding(
                        category="Latencia",
                        severity=FindingSeverity.HIGH,
                        title="Latencia p95 excede umbral",
                        description=(
                            f"La latencia p95 ({p95.value:.2f} ms) supera el umbral "
                            f"configurado ({test_plan.thresholds.p95_ms} ms)."
                        ),
                        evidence=f"p95={p95.value:.2f} ms, umbral={test_plan.thresholds.p95_ms} ms",
                        impact="Los usuarios experimentan respuestas lentas bajo carga.",
                        recommendation="Revisar workers, timeouts, pool de conexiones y caché.",
                    )
                )
            else:
                p95.status = "OK"
                p95.observation = "Dentro del umbral"

        # Analizar tasa de error
        error_rate = metrics_by_name.get("error_rate")
        if error_rate:
            if error_rate.value > test_plan.thresholds.error_rate_percent:
                severity = FindingSeverity.CRITICAL if error_rate.value > 20 else FindingSeverity.HIGH
                findings.append(
                    SecurityFinding(
                        category="Errores",
                        severity=severity,
                        title="Tasa de error superior al umbral",
                        description=(
                            f"La tasa de error ({error_rate.value:.2f}%) supera el umbral "
                            f"({test_plan.thresholds.error_rate_percent}%)."
                        ),
                        evidence=f"error_rate={error_rate.value:.2f}%, umbral={test_plan.thresholds.error_rate_percent}%",
                        impact="Perdida de disponibilidad y posible degradacion del servicio.",
                        recommendation="Revisar logs de aplicacion, health checks y circuit breakers.",
                    )
                )
            else:
                error_rate.status = "OK"
                error_rate.observation = "Dentro del umbral"

        # Analizar 5xx
        http_5xx = metrics_by_name.get("http_5xx")
        if http_5xx and http_5xx.value > 0:
            findings.append(
                SecurityFinding(
                    category="Disponibilidad",
                    severity=FindingSeverity.CRITICAL,
                    title="Respuestas HTTP 5xx detectadas",
                    description=f"Se detectaron {http_5xx.value} respuestas con error del servidor.",
                    evidence=f"http_5xx={http_5xx.value}",
                    impact="El servidor falla bajo carga, posible saturacion de recursos.",
                    recommendation="Revisar capacidad de CPU/memoria, autoscaling y limites de conexion.",
                )
            )

        # Analizar degradacion progresiva (ej: p90 vs p50)
        p90 = metrics_by_name.get("p90_latency_ms")
        p50 = metrics_by_name.get("p50_latency_ms")
        if p90 and p50 and p50.value > 0:
            ratio = p90.value / p50.value
            if ratio > 5:
                findings.append(
                    SecurityFinding(
                        category="Degradacion",
                        severity=FindingSeverity.MEDIUM,
                        title="Degradacion progresiva de latencia",
                        description=(
                            f"La relacion p90/p50 ({ratio:.2f}) indica cola de espera o "
                            f"inestabilidad bajo carga."
                        ),
                        evidence=f"p90={p90.value:.2f} ms, p50={p50.value:.2f} ms, ratio={ratio:.2f}",
                        impact="Algunas requests sufren latencias desproporcionadas.",
                        recommendation="Optimizar colas, revisar balanceo y recursos del backend.",
                    )
                )

        logger.info("Analisis completado: %d hallazgos detectados", len(findings))
        return findings
