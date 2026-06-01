"""Servicio de validacion de targets."""


from app.domain.entities.target import Target
from app.domain.exceptions.domain_exceptions import UnauthorizedTargetError, ValidationError
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class TargetValidatorService:
    """Valida que un target este autorizado y cumpla restricciones de seguridad."""

    def __init__(self, allowed_targets: list[Target]):
        self._allowed_targets = {t.name: t for t in allowed_targets}

    def validate(self, target_name: str) -> Target:
        """Valida que el target exista y este autorizado.

        Args:
            target_name: Nombre del target a validar.

        Returns:
            El target validado.

        Raises:
            ValidationError: Si el target no existe.
            UnauthorizedTargetError: Si no esta autorizado.
        """
        logger.info("Validando target: %s", target_name)

        if target_name not in self._allowed_targets:
            logger.error("Target no encontrado en allowlist: %s", target_name)
            raise ValidationError(f"Target '{target_name}' no existe en la configuracion.")

        target = self._allowed_targets[target_name]

        if not target.is_authorized():
            logger.error("Target no autorizado: %s", target_name)
            raise UnauthorizedTargetError(
                f"Target '{target_name}' no esta autorizado para pruebas (authorized=false)."
            )

        url_str = str(target.base_url)
        if not url_str.startswith(("http://", "https://")):
            logger.error("URL invalida para target %s: %s", target_name, url_str)
            raise ValidationError(f"La URL del target debe usar HTTP o HTTPS: {url_str}")

        logger.info("Target validado correctamente: %s (%s)", target.name, url_str)
        return target

    def get_allowed_target_names(self) -> list[str]:
        """Retorna los nombres de targets autorizados."""
        return [name for name, t in self._allowed_targets.items() if t.is_authorized()]
