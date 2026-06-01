"""Gestor de directorios y archivos de ejemplo."""

import json
from pathlib import Path

from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class DirectoryManager:
    """Crea y mantiene la estructura de carpetas y archivos de ejemplo."""

    def __init__(self, input_dir: Path, output_dir: Path):
        self._input_dir = input_dir
        self._output_dir = output_dir

    def ensure_directories(self) -> None:
        """Crea las carpetas de entrada y salida si no existen."""
        for directory in (self._input_dir, self._output_dir):
            directory.mkdir(parents=True, exist_ok=True)
            logger.info("Carpeta verificada: %s", directory)

    def create_example_files_if_missing(self) -> None:
        """Crea archivos de ejemplo si no existen."""
        self._create_targets_example()
        self._create_test_plan_example()
        self._create_hardening_example()

    def _create_targets_example(self) -> None:
        path = self._input_dir / "targets.json"
        if path.exists():
            return
        example = [
            {
                "name": "API QA",
                "base_url": "https://qa-api.empresa.com",
                "environment": "qa",
                "authorized": True,
                "owner": "Equipo DevSecOps",
                "max_vus": 100,
                "max_duration_minutes": 10,
            }
        ]
        path.write_text(json.dumps(example, indent=2), encoding="utf-8")
        logger.info("Archivo de ejemplo creado: %s", path)

    def _create_test_plan_example(self) -> None:
        path = self._input_dir / "test_plan.json"
        if path.exists():
            return
        example = {
            "tool": "k6",
            "mode": "dry-run",
            "scenario_name": "Prueba controlada de resistencia HTTP",
            "target_name": "API QA",
            "endpoint": "/health",
            "method": "GET",
            "vus": 20,
            "duration": "2m",
            "ramp_up": "30s",
            "ramp_down": "30s",
            "thresholds": {"p95_ms": 800, "error_rate_percent": 2},
        }
        path.write_text(json.dumps(example, indent=2), encoding="utf-8")
        logger.info("Archivo de ejemplo creado: %s", path)

    def _create_hardening_example(self) -> None:
        path = self._input_dir / "hardening_checklist.json"
        if path.exists():
            return
        example = {
            "linux": [
                {
                    "control": "net.ipv4.tcp_syncookies",
                    "expected_value": "1",
                    "description": "Activar SYN Cookies para mitigar SYN Flood",
                    "area": "Linux Kernel",
                }
            ],
            "web_server": [
                {
                    "control": "rate_limiting",
                    "expected_value": "true",
                    "description": "Rate limiting por IP configurado",
                    "area": "Nginx/Apache",
                }
            ],
            "infrastructure": [
                {
                    "control": "waf_or_cdn",
                    "expected_value": "true",
                    "description": "WAF o CDN activo",
                    "area": "Infraestructura",
                }
            ],
            "api": [
                {
                    "control": "rate_limiting_per_user",
                    "expected_value": "true",
                    "description": "Rate limiting por usuario o API key",
                    "area": "API",
                }
            ],
        }
        path.write_text(json.dumps(example, indent=2), encoding="utf-8")
        logger.info("Archivo de ejemplo creado: %s", path)
