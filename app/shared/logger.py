"""Configuracion centralizada de logging."""

import logging
import sys


def setup_logger(name: str = "d1_monitor", level: int = logging.INFO) -> logging.Logger:
    """Configura y retorna un logger con formato estandar.

    Args:
        name: Nombre del logger.
        level: Nivel de logging (INFO por defecto).

    Returns:
        Logger configurado.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(level)

        formatter = logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)-8s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
