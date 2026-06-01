"""Value object: Nivel de riesgo operativo."""

from enum import StrEnum


class RiskLevel(StrEnum):
    """Clasificacion de riesgo basada en el score calculado."""

    LOW = "Bajo"
    MEDIUM = "Medio"
    HIGH = "Alto"
    CRITICAL = "Critico"
