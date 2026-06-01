"""Entidad: Resultado de una metrica individual."""

from pydantic import BaseModel, Field


class MetricResult(BaseModel):
    """Representa una metrica recolectada durante la prueba.

    Attributes:
        name: Nombre de la metrica.
        value: Valor numerico obtenido.
        threshold: Umbral configurado (si aplica).
        status: Estado de la metrica respecto al umbral.
        observation: Nota u observacion adicional.
    """

    name: str = Field(..., description="Nombre de la metrica")
    value: float = Field(..., description="Valor obtenido")
    threshold: float | None = Field(default=None, description="Umbral configurado")
    status: str = Field(default="OK", description="Estado: OK, WARN, CRITICAL")
    observation: str = Field(default="", description="Observacion adicional")

    def __repr__(self) -> str:
        return f"MetricResult(name={self.name}, value={self.value}, status={self.status})"
