"""Configuracion centralizada del proyecto."""

from pathlib import Path

from app.shared.constants import DATOS_ENTRADA, DATOS_SALIDA


class Settings:
    """Configuracion general del monitor de resiliencia."""

    # Rutas
    INPUT_DIR: Path = DATOS_ENTRADA
    OUTPUT_DIR: Path = DATOS_SALIDA

    # Limites globales de seguridad
    ABSOLUTE_MAX_VUS: int = 1000
    ABSOLUTE_MAX_DURATION_MINUTES: int = 60

    # Herramientas
    ENABLED_TOOLS: list[str] = ["k6", "locust"]

    # Modo por defecto
    DEFAULT_MODE: str = "dry-run"

    # Reportes
    REPORT_BASENAME: str = "dos_resilience_report"

    # User-Agent
    USER_AGENT: str = "D1-Resilience-Monitor/1.0 (Defensive Load Test; Authorized QA)"

    # Timeouts
    REQUEST_TIMEOUT_SECONDS: int = 30
    CONNECTION_TIMEOUT_SECONDS: int = 10

    # Scoring
    SCORE_ERROR_RATE_HIGH: float = 20.0
    SCORE_P95_CRITICAL: float = 3000.0


settings = Settings()
