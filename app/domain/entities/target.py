"""Entidad: Target autorizado para pruebas de resiliencia."""

from pydantic import BaseModel, Field, HttpUrl


class Target(BaseModel):
    """Representa un objetivo autorizado para pruebas defensivas.

    Attributes:
        name: Nombre identificador del target.
        base_url: URL base del servicio (debe ser HTTP/HTTPS).
        environment: Entorno (qa, staging, production, etc.).
        authorized: Indica si esta autorizado para pruebas.
        owner: Equipo o persona responsable.
        max_vus: Maximo de usuarios virtuales permitidos.
        max_duration_minutes: Duracion maxima permitida en minutos.
    """

    name: str = Field(..., min_length=1, description="Nombre del target")
    base_url: HttpUrl = Field(..., description="URL base del servicio")
    environment: str = Field(default="qa", description="Entorno del target")
    authorized: bool = Field(default=False, description="Autorizado para pruebas")
    owner: str = Field(default="", description="Responsable del target")
    max_vus: int = Field(default=0, ge=0, description="Maximo VUs permitidos")
    max_duration_minutes: int = Field(default=0, ge=0, description="Duracion maxima en minutos")

    def is_authorized(self) -> bool:
        """Retorna True si el target esta autorizado para pruebas."""
        return self.authorized is True

    def __repr__(self) -> str:
        return (
            f"Target(name={self.name}, env={self.environment}, "
            f"authorized={self.authorized}, max_vus={self.max_vus})"
        )
