"""Constantes globales del proyecto D1."""

from pathlib import Path

# Rutas base
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
DATOS_ENTRADA = PROJECT_ROOT / "datos_entrada"
DATOS_SALIDA = PROJECT_ROOT / "datos_salida"

# Limites de seguridad por defecto
DEFAULT_MAX_VUS = 50
DEFAULT_MAX_DURATION_MINUTES = 5
ABSOLUTE_MAX_VUS = 1000
ABSOLUTE_MAX_DURATION_MINUTES = 60

# Herramientas permitidas
SUPPORTED_TOOLS = ["k6", "locust", "jmeter", "wrk", "wrk2"]
ENABLED_TOOLS = ["k6", "locust"]

# Modos de ejecucion
SUPPORTED_MODES = ["dry-run", "k6", "locust", "analysis-only"]
DEFAULT_MODE = "dry-run"

# Metodos HTTP permitidos por defecto
SAFE_HTTP_METHODS = ["GET", "HEAD", "OPTIONS"]
RISKY_HTTP_METHODS = ["POST", "PUT", "PATCH", "DELETE"]
DEFAULT_HTTP_METHOD = "GET"

# User-Agent identificable
DEFAULT_USER_AGENT = "D1-Resilience-Monitor/1.0 (Defensive Load Test; Authorized QA)"

# Timeouts
DEFAULT_REQUEST_TIMEOUT_SECONDS = 30
DEFAULT_CONNECTION_TIMEOUT_SECONDS = 10

# Scoring de riesgo operativo
RISK_SCORE_THRESHOLDS = {
    "error_rate_high": 20.0,       # >20% error rate -> score base 90
    "p95_critical": 3000.0,        # >3000ms p95 -> score base 80
    "p95_high": 1500.0,            # >1500ms p95 -> score base 50
    "p95_medium": 800.0,           # >800ms p95 -> score base 25
    "error_rate_medium": 5.0,      # >5% error rate -> score base 25
    "error_rate_low": 1.0,         # >1% error rate -> score base 10
    "http_5xx_threshold": 10.0,    # >10% 5xx -> score base 85
    "degradation_rps_drop": 50.0,  # >50% drop RPS -> score base 75
}

# Clasificacion de riesgo
RISK_LEVELS = {
    "LOW": (0, 20),
    "MEDIUM": (21, 50),
    "HIGH": (51, 75),
    "CRITICAL": (76, 100),
}

# Nombres de reportes
REPORT_BASENAME = "dos_resilience_report"
REPORT_EXTENSIONS = {
    "excel": ".xlsx",
    "json": ".json",
    "pdf": ".pdf",
}

# Formato de fecha
DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
ISO_DATETIME_FORMAT = "%Y-%m-%dT%H:%M:%S"

# Recomendaciones base (mapeo de hallazgos a recomendaciones)
BASE_RECOMMENDATIONS = {
    "high_error_rate": {
        "priority": "CRITICAL",
        "area": "Infraestructura",
        "recommendation": "Activar o verificar SYN Cookies en Linux (net.ipv4.tcp_syncookies=1). Configurar rate limiting por IP en firewall o WAF.",
        "expected_benefit": "Reducir impacto de conexiones half-open y trafico abusivo."
    },
    "high_latency": {
        "priority": "HIGH",
        "area": "Servidor Web",
        "recommendation": "Revisar límites de workers del servidor web (Nginx/Apache). Ajustar timeouts y optimizar pool de conexiones.",
        "expected_benefit": "Mejorar tiempo de respuesta bajo carga concurrente."
    },
    "high_5xx": {
        "priority": "CRITICAL",
        "area": "Aplicacion",
        "recommendation": "Revisar logs de error, health checks y circuit breakers. Separar endpoints críticos y agregar graceful degradation.",
        "expected_benefit": "Evitar cascada de fallos y mantener disponibilidad parcial."
    },
    "degradation": {
        "priority": "HIGH",
        "area": "Escalabilidad",
        "recommendation": "Evaluar autoscaling, balanceador de carga y caché distribuido. Revisar conexiones a base de datos.",
        "expected_benefit": "Absorber picos de trafico sin degradacion visible."
    },
    "general": {
        "priority": "MEDIUM",
        "area": "DevSecOps",
        "recommendation": "Usar WAF o CDN (Cloudflare/AWS CloudFront). Evaluar AWS Shield o Azure DDoS Protection. Centralizar logs y configurar alertas.",
        "expected_benefit": "Mitigacion volumetrica y deteccion temprana de anomalias."
    }
}

# Checklist areas
CHECKLIST_AREAS = ["linux", "web_server", "infrastructure", "api"]
