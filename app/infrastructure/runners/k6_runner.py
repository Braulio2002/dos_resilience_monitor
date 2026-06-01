"""Runner para ejecutar k6 de forma segura."""

import tempfile
from pathlib import Path

from app.application.interfaces.load_test_runner_interface import LoadTestRunnerInterface
from app.application.services.k6_script_builder_service import K6ScriptBuilderService
from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.domain.entities.test_result import TestResult
from app.domain.exceptions.domain_exceptions import ToolNotInstalledError
from app.infrastructure.runners.dry_run_runner import DryRunRunner
from app.shared.command_utils import is_command_available, run_command
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class K6Runner(LoadTestRunnerInterface):
    """Ejecuta pruebas con k6 usando subprocess de forma segura (sin shell=True)."""

    def __init__(self, dry_run_fallback: bool = True):
        self._dry_run_fallback = dry_run_fallback
        self._script_builder = K6ScriptBuilderService()

    def is_available(self) -> bool:
        """Verifica si k6 esta instalado."""
        return is_command_available("k6")

    def run(self, test_plan: TestPlan, target: Target) -> TestResult:
        """Genera script, ejecuta k6 y parsea resultados.

        Args:
            test_plan: Plan de prueba.
            target: Target autorizado.

        Returns:
            TestResult con metricas reales o simuladas.
        """
        if not self.is_available():
            msg = "k6 no esta instalado o no se encuentra en PATH."
            logger.error(msg)
            if self._dry_run_fallback:
                logger.warning("Usando dry-run como fallback")
                return DryRunRunner().run(test_plan, target)
            raise ToolNotInstalledError(msg)

        logger.info("Ejecutando prueba con k6 para %s", target.name)

        # Generar script temporal
        with tempfile.TemporaryDirectory() as tmpdir:
            script_path = Path(tmpdir) / "d1_test.js"
            self._script_builder.build(test_plan, target, script_path)

            output_json = Path(tmpdir) / "k6_output.json"

            # Ejecutar k6 sin shell=True
            args = [
                "k6",
                "run",
                "--out",
                f"json={output_json}",
                str(script_path),
            ]

            logger.info("Comando k6: %s", " ".join(args))
            try:
                result = run_command(args, timeout=3600)
                if result.returncode != 0:
                    logger.error("k6 fallo: %s", result.stderr)
                    # Fallback a dry-run si falla
                    if self._dry_run_fallback:
                        return DryRunRunner().run(test_plan, target)
                    raise RuntimeError(f"k6 fallo: {result.stderr}")
            except FileNotFoundError as exc:
                logger.error("No se pudo ejecutar k6: %s", exc)
                if self._dry_run_fallback:
                    return DryRunRunner().run(test_plan, target)
                raise ToolNotInstalledError("k6 no encontrado") from exc

            # Parsear resultados
            from app.application.services.test_result_parser_service import (
                TestResultParserService,
            )

            parser = TestResultParserService()
            test_result = parser.parse_k6_json(output_json)
            test_result.target = target.name
            test_result.mode = "k6"
            test_result.tool_used = "k6"

            return test_result
