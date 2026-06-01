"""Entidad: Plan de prueba de resiliencia."""

from pydantic import BaseModel, Field, field_validator


class Thresholds(BaseModel):
    """Umbrales de aceptacion para la prueba."""

    p95_ms: float = Field(default=800.0, gt=0, description="Latencia p95 maxima aceptable en ms")
    error_rate_percent: float = Field(default=2.0, ge=0, le=100, description="Tasa de error maxima aceptable")


class TestPlan(BaseModel):
    """Plan de prueba de resiliencia."""
    # Evitar que pytest lo recolecte como clase de test
    __test__ = False
    """Representa la configuracion de una prueba de resiliencia.

    Attributes:
        tool: Herramienta a utilizar (k6, locust, etc.).
        mode: Modo de ejecucion (dry-run, k6, locust, analysis-only).
        scenario_name: Nombre descriptivo del escenario.
        target_name: Nombre del target a probar (debe existir en targets.json).
        endpoint: Endpoint relativo a probar.
        method: Metodo HTTP (solo GET por defecto; POST/PUT/PATCH/DELETE requieren explicitacion).
        vus: Numero de usuarios virtuales.
        duration: Duracion de la prueba (ej: '2m', '30s').
        ramp_up: Tiempo de rampa ascendente.
        ramp_down: Tiempo de rampa descendente.
        thresholds: Umbrales de aceptacion.
        allow_write_methods: Flag para permitir metodos de escritura (POST, PUT, etc.).
    """

    tool: str = Field(..., min_length=1, description="Herramienta de prueba")
    mode: str = Field(default="dry-run", description="Modo de ejecucion")
    scenario_name: str = Field(default="Resilience Test", description="Nombre del escenario")
    target_name: str = Field(..., min_length=1, description="Nombre del target")
    endpoint: str = Field(default="/health", description="Endpoint a probar")
    method: str = Field(default="GET", description="Metodo HTTP")
    vus: int = Field(default=1, ge=1, description="Usuarios virtuales")
    duration: str = Field(default="1m", description="Duracion de la prueba")
    ramp_up: str = Field(default="10s", description="Rampa ascendente")
    ramp_down: str = Field(default="10s", description="Rampa descendente")
    thresholds: Thresholds = Field(default_factory=Thresholds, description="Umbrales de aceptacion")
    allow_write_methods: bool = Field(default=False, description="Permitir metodos de escritura")

    @field_validator("method")
    @classmethod
    def method_must_be_valid(cls, v: str) -> str:
        """Valida que el metodo HTTP sea valido."""
        allowed = {"GET", "HEAD", "OPTIONS", "POST", "PUT", "PATCH", "DELETE", "TRACE", "CONNECT"}
        upper = v.upper()
        if upper not in allowed:
            raise ValueError(f"Metodo HTTP no permitido: {v}")
        return upper

    def is_write_method(self) -> bool:
        """Retorna True si el metodo es de escritura."""
        return self.method in {"POST", "PUT", "PATCH", "DELETE"}

    def __repr__(self) -> str:
        return (
            f"TestPlan(tool={self.tool}, mode={self.mode}, target={self.target_name}, "
            f"vus={self.vus}, duration={self.duration})"
        )
