"""Entidad: Hallazgo de seguridad o rendimiento."""

from pydantic import BaseModel, Field

from app.domain.value_objects.finding_severity import FindingSeverity


class SecurityFinding(BaseModel):
    """Representa un hallazgo detectado durante el analisis.

    Attributes:
        category: Categoria del hallazgo (Latencia, Error, Disponibilidad, etc.).
        severity: Severidad del hallazgo.
        title: Titulo corto del hallazgo.
        description: Descripcion detallada.
        evidence: Evidencia numerica o textual.
        impact: Impacto en el negocio o sistema.
        recommendation: Recomendacion concreta para mitigar.
    """

    category: str = Field(..., description="Categoria del hallazgo")
    severity: FindingSeverity = Field(..., description="Severidad")
    title: str = Field(..., description="Titulo del hallazgo")
    description: str = Field(..., description="Descripcion detallada")
    evidence: str = Field(default="", description="Evidencia")
    impact: str = Field(default="", description="Impacto")
    recommendation: str = Field(default="", description="Recomendacion")

    def __repr__(self) -> str:
        return f"SecurityFinding(severity={self.severity.value}, title={self.title})"
