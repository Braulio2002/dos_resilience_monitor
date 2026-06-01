"""Value object: Herramientas de prueba soportadas."""

from enum import StrEnum


class SupportedTool(StrEnum):
    """Herramientas de load testing permitidas y seguras."""

    K6 = "k6"
    LOCUST = "locust"
    JMETER = "jmeter"
    WRK = "wrk"
    WRK2 = "wrk2"
