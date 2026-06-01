"""Value object: Severidad de un hallazgo de seguridad."""

from enum import StrEnum


class FindingSeverity(StrEnum):
    """Escala de severidad para hallazgos."""

    INFO = "Info"
    LOW = "Bajo"
    MEDIUM = "Medio"
    HIGH = "Alto"
    CRITICAL = "Critico"
