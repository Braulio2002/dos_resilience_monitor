"""Entidad: Resultado global de una prueba de resiliencia."""

from datetime import datetime

from pydantic import BaseModel, Field

from app.domain.entities.metric_result import MetricResult
from app.domain.entities.security_finding import SecurityFinding
from app.domain.value_objects.risk_level import RiskLevel


class TestResult(BaseModel):
    """Resultado consolidado de una ejecucion de prueba.

    Attributes:
        target: Nombre del target evaluado.
        tool_used: Herramienta utilizada.
        mode: Modo de ejecucion.
        metrics: Lista de metricas recolectadas.
        findings: Lista de hallazgos detectados.
        risk_score: Score de riesgo calculado (0-100).
        risk_level: Nivel de riesgo clasificado.
        generated_at: Fecha/hora de generacion.
    """

    target: str = Field(..., description="Target evaluado")
    tool_used: str = Field(..., description="Herramienta utilizada")
    mode: str = Field(..., description="Modo de ejecucion")
    metrics: list[MetricResult] = Field(default_factory=list, description="Metricas")
    findings: list[SecurityFinding] = Field(default_factory=list, description="Hallazgos")
    risk_score: int = Field(default=0, ge=0, le=100, description="Score de riesgo")
    risk_level: RiskLevel = Field(default=RiskLevel.LOW, description="Nivel de riesgo")
    generated_at: datetime = Field(default_factory=datetime.now, description="Fecha de generacion")

    def __repr__(self) -> str:
        return (
            f"TestResult(target={self.target}, tool={self.tool_used}, "
            f"score={self.risk_score}, level={self.risk_level.value})"
        )
