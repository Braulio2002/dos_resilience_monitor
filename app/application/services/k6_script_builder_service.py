"""Servicio para generar scripts k6 seguros."""

from pathlib import Path
from typing import Any

from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan
from app.shared.constants import DEFAULT_USER_AGENT
from app.shared.logger import setup_logger

logger = setup_logger(__name__)


class K6ScriptBuilderService:
    """Genera scripts JavaScript para k6 que realizan pruebas HTTP controladas y seguras."""

    def build(self, test_plan: TestPlan, target: Target, output_path: Path) -> Path:
        """Genera un script k6 en la ruta indicada.

        Args:
            test_plan: Plan de prueba.
            target: Target autorizado.
            output_path: Ruta donde guardar el script .js.

        Returns:
            Ruta del script generado.
        """
        logger.info("Generando script k6 para %s en %s", target.name, output_path)

        url = f"{target.base_url.rstrip('/')}/{test_plan.endpoint.lstrip('/')}"
        thresholds = test_plan.thresholds.model_dump()

        script = self._generate_script(test_plan, url, thresholds)
        output_path.write_text(script, encoding="utf-8")

        logger.info("Script k6 generado: %s", output_path)
        return output_path

    def _generate_script(
        self, test_plan: TestPlan, url: str, thresholds: dict[str, Any]
    ) -> str:
        """Construye el contenido JS del script k6."""
        p95_threshold = thresholds.get("p95_ms", 800)
        error_rate_threshold = thresholds.get("error_rate_percent", 2)

        # Solo metodos seguros por defecto; POST/PUT/etc solo si se explicito
        method = test_plan.method.upper()
        body_param = ""
        if method in ("POST", "PUT", "PATCH"):
            # No enviamos payloads destructivos; solo headers vacios o dummy
            body_param = '\n      body: JSON.stringify({ "d1_test": true }),'

        script = f"""import http from 'k6/http';
import {{ check, sleep }} from 'k6';
import {{ Rate, Trend }} from 'k6/metrics';

export const options = {{
  scenarios: {{
    controlled_load: {{
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        {{ duration: '{test_plan.ramp_up}', target: {test_plan.vus} }},
        {{ duration: '{test_plan.duration}', target: {test_plan.vus} }},
        {{ duration: '{test_plan.ramp_down}', target: 0 }},
      ],
      gracefulRampDown: '10s',
    }},
  }},
  thresholds: {{
    http_req_duration: ['p(95)<{p95_threshold}'],
    http_req_failed: ['rate<{error_rate_threshold / 100}'],
  }},
}};

const USER_AGENT = '{DEFAULT_USER_AGENT}';

export default function () {{
  const params = {{
    headers: {{
      'User-Agent': USER_AGENT,
      'X-D1-Test': 'authorized-defensive-test',
    }},
  }};

  const res = http.{method.lower()}('{url}', params{body_param});

  check(res, {{
    'status is 2xx or 3xx': (r) => r.status >= 200 && r.status < 400,
  }});

  sleep(1);
}}
"""
        return script
