"""Servicio para generar configuraciones Locust seguras."""

from pathlib import Path

from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.shared.constants import DEFAULT_USER_AGENT
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class LocustConfigBuilderService:
    """Genera un locustfile.py seguro y controlado."""

    def build(self, test_plan: TestPlan, target: Target, output_path: Path) -> Path:
        """Genera el archivo locustfile.py.

        Args:
            test_plan: Plan de prueba.
            target: Target autorizado.
            output_path: Ruta de salida (debe terminar en .py).

        Returns:
            Ruta del archivo generado.
        """
        logger.info("Generando locustfile para %s en %s", target.name, output_path)

        url = f"{target.base_url.rstrip('/')}/{test_plan.endpoint.lstrip('/')}"
        method = test_plan.method.upper()

        # Locust usa clases; generamos una task segura
        content = self._generate_locustfile(test_plan, url, method)
        output_path.write_text(content, encoding="utf-8")

        logger.info("Locustfile generado: %s", output_path)
        return output_path

    def _generate_locustfile(self, test_plan: TestPlan, url: str, method: str) -> str:
        """Construye el contenido del locustfile."""
        return f"""from locust import HttpUser, task, between

class D1ResilienceUser(HttpUser):
    host = "{test_plan.target_name}"
    wait_time = between(1, 2)

    def on_start(self):
        self.client.headers.update({{
            "User-Agent": "{DEFAULT_USER_AGENT}",
            "X-D1-Test": "authorized-defensive-test",
        }})

    @task
    def controlled_request(self):
        self.client.{method.lower()}("{url}", name="{test_plan.endpoint}")
"""
