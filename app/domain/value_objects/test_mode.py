"""Value object: Modo de ejecucion de prueba."""

from enum import StrEnum


class TestMode(StrEnum):
    """Modos permitidos para ejecutar una prueba de resiliencia."""

    DRY_RUN = "dry-run"
    K6 = "k6"
    LOCUST = "locust"
    ANALYSIS_ONLY = "analysis-only"
