"""Servicio de validacion del plan de prueba."""

from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.exceptions.domain_exceptions import LimitExceededError, ValidationError
from app.shared.date_utils import parse_duration_to_minutes
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class TestPlanValidatorService:
    """Valida que el plan de prueba cumpla limites de seguridad."""

    def validate(self, test_plan: TestPlan, target: Target) -> None:
        """Valida el plan contra las restricciones del target y globales.

        Args:
            test_plan: Plan de prueba a validar.
            target: Target autorizado con sus limites.

        Raises:
            ValidationError: Si hay errores de configuracion basicos.
            LimitExceededError: Si se exceden limites de seguridad.
        """
        logger.info("Validando plan de prueba para target: %s", target.name)

        # Validar metodo HTTP
        if test_plan.is_write_method() and not test_plan.allow_write_methods:
            logger.error(
                "Metodo destructivo/escritura bloqueado por defecto: %s", test_plan.method
            )
            raise ValidationError(
                f"Metodo HTTP '{test_plan.method}' esta bloqueado por defecto. "
                "Use 'allow_write_methods=true' solo si esta explicitamente autorizado."
            )

        # Validar concurrencia
        if test_plan.vus > target.max_vus:
            logger.error(
                "VUs excedido: %d > max_vus=%d", test_plan.vus, target.max_vus
            )
            raise LimitExceededError(
                f"Concurrencia {test_plan.vus} excede el maximo permitido ({target.max_vus}) "
                f"para el target '{target.name}'."
            )

        # Validar duracion
        try:
            duration_minutes = parse_duration_to_minutes(test_plan.duration)
        except ValueError as exc:
            logger.error("Duracion invalida: %s", test_plan.duration)
            raise ValidationError(f"Duracion invalida: {exc}") from exc

        if duration_minutes > target.max_duration_minutes:
            logger.error(
                "Duracion excedida: %.2f min > max=%d min", duration_minutes, target.max_duration_minutes
            )
            raise LimitExceededError(
                f"Duracion {test_plan.duration} ({duration_minutes:.2f} min) excede el maximo "
                f"permitido ({target.max_duration_minutes} min) para el target '{target.name}'."
            )

        # Validar que la herramienta este soportada
        supported_tools = {"k6", "locust", "jmeter", "wrk", "wrk2"}
        if test_plan.tool.lower() not in supported_tools:
            logger.error("Herramienta no soportada: %s", test_plan.tool)
            raise ValidationError(f"Herramienta '{test_plan.tool}' no esta soportada.")

        logger.info("Plan de prueba validado correctamente")
