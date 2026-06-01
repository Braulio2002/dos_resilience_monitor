"""Servicio de resumen ejecutivo."""


from app.domain.entities.metric_result import MetricResult
from app.domain.entities.security_finding import SecurityFinding
from app.domain.value_objects.risk_level import RiskLevel
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class ExecutiveSummaryService:
    """Genera un resumen ejecutivo en texto legible."""

    def generate(
        self,
        target_name: str,
        tool: str,
        mode: str,
        metrics: list[MetricResult],
        findings: list[SecurityFinding],
        risk_score: int,
        risk_level: RiskLevel,
    ) -> str:
        """Genera un resumen ejecutivo en formato texto.

        Args:
            target_name: Nombre del target.
            tool: Herramienta utilizada.
            mode: Modo de ejecucion.
            metrics: Metricas obtenidas.
            findings: Hallazgos detectados.
            risk_score: Score de riesgo.
            risk_level: Nivel de riesgo.

        Returns:
            Texto del resumen ejecutivo.
        """
        logger.info("Generando resumen ejecutivo")

        metrics_by_name = {m.name: m for m in metrics}

        total = int(metrics_by_name.get("total_requests", MetricResult(name="", value=0)).value)
        error_rate = metrics_by_name.get("error_rate", MetricResult(name="", value=0)).value
        p95 = metrics_by_name.get("p95_latency_ms", MetricResult(name="", value=0)).value
        rps = metrics_by_name.get("requests_per_second", MetricResult(name="", value=0)).value

        lines = [
            "=" * 60,
            "RESUMEN EJECUTIVO - D1 Resilience Monitor",
            "=" * 60,
            f"Target         : {target_name}",
            f"Herramienta    : {tool}",
            f"Modo           : {mode}",
            f"Total Requests : {total}",
            f"Error Rate     : {error_rate:.2f}%",
            f"Latencia p95   : {p95:.2f} ms",
            f"RPS            : {rps:.2f}",
            f"Score Riesgo   : {risk_score}/100",
            f"Nivel Riesgo   : {risk_level.value}",
            "-" * 60,
            f"Hallazgos      : {len(findings)}",
        ]

        if findings:
            lines.append("Hallazgos criticos:")
            for f in findings[:5]:
                lines.append(f"  - [{f.severity.value}] {f.title}")
        else:
            lines.append("Sin hallazgos criticos detectados.")

        lines.append("=" * 60)

        return "\n".join(lines)
