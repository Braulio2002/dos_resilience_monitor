"""Entidad: Reporte completo de resiliencia."""

from datetime import datetime

from pydantic import BaseModel, Field

from app.domain.entities.metric_result import MetricResult
from app.domain.entities.security_finding import SecurityFinding
from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.entities.test_result import TestResult


class ReportMetadata(BaseModel):
    """Metadatos del reporte."""

    report_version: str = Field(default="1.0.0")
    generated_at: datetime = Field(default_factory=datetime.now)
    generator: str = Field(default="D1-Resilience-Monitor")
    disclaimer: str = Field(
        default=(
            "Este reporte fue generado por una herramienta defensiva autorizada. "
            "Solo debe usarse en infraestructura propia o con permiso explicito."
        )
    )


class ChecklistItem(BaseModel):
    """Item del checklist de hardening."""

    area: str = Field(..., description="Area del control")
    control: str = Field(..., description="Nombre del control")
    expected_value: str = Field(..., description="Valor esperado")
    current_value: str = Field(default="", description="Valor actual si se conoce")
    status: str = Field(default="PENDIENTE", description="Estado del control")
    recommendation: str = Field(default="", description="Recomendacion para cumplir")


class RecommendationItem(BaseModel):
    """Recomendacion generada por el sistema."""

    priority: str = Field(..., description="Prioridad")
    area: str = Field(..., description="Area afectada")
    recommendation: str = Field(..., description="Texto de la recomendacion")
    expected_benefit: str = Field(default="", description="Beneficio esperado")


class ErrorLogEntry(BaseModel):
    """Entrada de error durante la ejecucion."""

    module: str = Field(..., description="Modulo donde ocurrio")
    error_type: str = Field(..., description="Tipo de error")
    error_message: str = Field(..., description="Mensaje de error")
    timestamp: datetime = Field(default_factory=datetime.now)


class ResilienceReport(BaseModel):
    """Reporte consolidado de resiliencia DoS.

    Attributes:
        metadata: Metadatos del reporte.
        target: Informacion del target.
        test_plan: Plan de prueba ejecutado.
        test_result: Resultado de la prueba.
        metrics: Metricas detalladas.
        findings: Hallazgos detectados.
        hardening_checklist: Checklist de hardening.
        recommendations: Recomendaciones generadas.
        errors: Errores ocurridos durante el proceso.
    """

    metadata: ReportMetadata = Field(default_factory=ReportMetadata)
    target: Target
    test_plan: TestPlan
    test_result: TestResult
    metrics: list[MetricResult] = Field(default_factory=list)
    findings: list[SecurityFinding] = Field(default_factory=list)
    hardening_checklist: list[ChecklistItem] = Field(default_factory=list)
    recommendations: list[RecommendationItem] = Field(default_factory=list)
    errors: list[ErrorLogEntry] = Field(default_factory=list)
    generated_at: datetime = Field(default_factory=datetime.now)

    def add_error(self, module: str, error_type: str, message: str) -> None:
        """Agrega un error al log sin detener el proceso."""
        self.errors.append(ErrorLogEntry(module=module, error_type=error_type, error_message=message))

    def __repr__(self) -> str:
        return f"ResilienceReport(target={self.target.name}, score={self.test_result.risk_score})"
