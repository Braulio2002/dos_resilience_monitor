"""Utilidades para manejo de fechas."""

from datetime import datetime

from app.shared.constants import DATETIME_FORMAT, ISO_DATETIME_FORMAT


def now_str(fmt: str = DATETIME_FORMAT) -> str:
    """Retorna la fecha/actual actual como string.

    Args:
        fmt: Formato de fecha deseado.

    Returns:
        String con la fecha/hora actual.
    """
    return datetime.now().strftime(fmt)


def iso_now() -> str:
    """Retorna la fecha/hora actual en formato ISO."""
    return datetime.now().strftime(ISO_DATETIME_FORMAT)


def parse_duration_to_minutes(duration_str: str) -> float:
    """Convierte una duracion de k6 (ej: '2m', '30s') a minutos.

    Args:
        duration_str: Cadena de duracion con unidad (s, m, h).

    Returns:
        Duracion en minutos.

    Raises:
        ValueError: Si la unidad no es reconocida.
    """
    duration_str = duration_str.strip().lower()
    if not duration_str:
        return 0.0

    unit = duration_str[-1]
    try:
        value = float(duration_str[:-1])
    except ValueError as exc:
        raise ValueError(f"Duracion invalida: {duration_str}") from exc

    multipliers = {"s": 1 / 60, "m": 1, "h": 60}
    if unit not in multipliers:
        raise ValueError(f"Unidad de tiempo no reconocida: {unit}")

    return value * multipliers[unit]
