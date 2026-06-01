"""Excepciones propias del dominio."""


class D1BaseError(Exception):
    """Excepcion base para el dominio D1."""

    pass


class UnauthorizedTargetError(D1BaseError):
    """El target no esta autorizado para pruebas."""

    pass


class LimitExceededError(D1BaseError):
    """Se excedio un limite de seguridad (concurrencia, duracion, etc.)."""

    pass


class InvalidConfigurationError(D1BaseError):
    """La configuracion es invalida o incompleta."""

    pass


class ToolNotInstalledError(D1BaseError):
    """La herramienta de prueba no esta instalada o no se encuentra en PATH."""

    pass


class ValidationError(D1BaseError):
    """Error generico de validacion."""

    pass
