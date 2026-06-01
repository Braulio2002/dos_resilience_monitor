"""Runner para ejecutar Locust de forma segura."""

import tempfile
from pathlib import Path

from app.application.interfaces.load_test_runner_interface import LoadTestRunnerInterface
from app.application.services.locust_config_builder_service import LocustConfigBuilderService
from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.entities.test_result import TestResult
from app.domain.exceptions.domain_exceptions import ToolNotInstalledError
from app.infrastructure.runners.dry_run_runner import DryRunRunner
from app.shared.command_utils import is_command_available, run_command
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class LocustRunner(LoadTestRunnerInterface):
    """Ejecuta pruebas con Locust usando subprocess seguro."""

    def __init__(self, dry_run_fallback: bool = True):
        self._dry_run_fallback = dry_run_fallback
        self._config_builder = LocustConfigBuilderService()

    def is_available(self) -> bool:
        """Verifica si locust esta instalado."""
        return is_command_available("locust")

    def run(self, test_plan: TestPlan, target: Target) -> TestResult:
        """Genera locustfile, ejecuta Locust y parsea resultados.

        Args:
            test_plan: Plan de prueba.
            target: Target autorizado.

        Returns:
            TestResult con metricas.
        """
        if not self.is_available():
            msg = "Locust no esta instalado o no se encuentra en PATH."
            logger.error(msg)
            if self._dry_run_fallback:
                logger.warning("Usando dry-run como fallback")
                return DryRunRunner().run(test_plan, target)
            raise ToolNotInstalledError(msg)

        logger.info("Ejecutando prueba con Locust para %s", target.name)

        with tempfile.TemporaryDirectory() as tmpdir:
            locustfile = Path(tmpdir) / "locustfile.py"
            self._config_builder.build(test_plan, target, locustfile)

            stats_csv = Path(tmpdir) / "stats.csv"
            args = [
                "locust",
                "-f",
                str(locustfile),
                "--headless",
                "-u",
                str(test_plan.vus),
                "-r",
                str(max(1, test_plan.vus // 10)),
                "--run-time",
                test_plan.duration,
                "--csv",
                str(stats_csv).replace(".csv", ""),
            ]

            logger.info("Comando locust: %s", " ".join(args))
            try:
                result = run_command(args, timeout=3600)
                if result.returncode != 0:
                    logger.error("Locust fallo: %s", result.stderr)
                    if self._dry_run_fallback:
                        return DryRunRunner().run(test_plan, target)
                    raise RuntimeError(f"Locust fallo: {result.stderr}")
            except FileNotFoundError as exc:
                logger.error("No se pudo ejecutar Locust: %s", exc)
                if self._dry_run_fallback:
                    return DryRunRunner().run(test_plan, target)
                raise ToolNotInstalledError("Locust no encontrado") from exc

            # Parsear resultados CSV (simplificado)
            from app.application.services.test_result_parser_service import (
                TestResultParserService,
            )

            parser = TestResultParserService()
            test_result = parser.parse_locust_csv(stats_csv)
            test_result.target = target.name
            test_result.mode = "locust"
            test_result.tool_used = "locust"

            return test_result
