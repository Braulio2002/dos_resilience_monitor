# 🛡️ D1 · Monitor y Orquestador Defensivo de Resistencia DoS
### *Defensive HTTP Load Testing, Resilience Auditing & Hardening Compliance Orchestrator*

---

```
  ██████╗  ██████╗ ███████╗    ███████╗███████╗███████╗██╗██╗     ██╗███████╗███╗   ██╗ ██████╗
  ██╔══██╗██╔═══██╗██╔════╝    ██╔════╝██╔════╝██╔════╝██║██║     ██║██╔════╝████╗  ████║██╔═══██╗
  ██║  ██║██║   ██║███████╗    █████╗  ███████╗███████╗██║██║     ██║█████╗  ██╔████╔██║██║   ██║
  ██║  ██║██║   ██║╚════██║    ██╔══╝  ╚════██║╚════██║██║██║     ██║██╔══╝  ██║╚██╔╝██║██║   ██║
  ██████╔╝╚██████╔╝███████║    ███████╗███████║███████║██║███████╗██║███████╗██║ ╚═╝ ██║╚██████╔╝
  ╚═════╝  ╚═════╝ ╚══════╝    ╚══════╝╚══════╝╚══════╝╚═╝╚══════╝╚═╝╚══════╝╚═╝     ╚═╝ ╚═════╝
```

---

## 📖 TABLA DE CONTENIDOS

1. [Introducción y Objetivos](#-introducción-y-objetivos)
2. [Alineación con Estándares y Frameworks Defensivos](#-alineación-con-estándares-y-frameworks-defensivos)
3. [Advertencia Legal y Uso Seguro](#-advertencia-legal-y-uso-seguro)
4. [Mermaid: Arquitectura de Componentes y Flujo de Control](#-mermaid-arquitectura-de-componentes-y-flujo-de-control)
5. [Estructura Física del Proyecto](#-estructura-física-del-proyecto)
6. [Instalación y Aprovisionamiento](#%EF%B8%8F-instalación-y-aprovisionamiento)
7. [Guía Completa de Operación](#-guía-completa-de-operación)
8. [Detalle y Mapeo de Reportes (Excel Multihidra)](#-detalle-y-mapeo-de-reportes-excel-multihidra)
9. [Fórmula de Riesgo y Scoring Ponderado](#-fórmula-de-riesgo-y-scoring-ponderado)
10. [Integración en DevSecOps (CI/CD Pipeline)](#-integración-en-devsecops-cicd-pipeline)
11. [Guía de Extensibilidad (Añadir Herramientas en 5 Minutos)](#-guía-de-extensibilidad-añadir-herramientas-en-5-minutos)
12. [Resolución de Problemas (Troubleshooting)](#-resolución-de-problemas-troubleshooting)
13. [Suite de Pruebas y Aseguramiento](#-suite-de-pruebas-y-aseguramiento)
14. [Roadmap y Futuras Mejoras](#-roadmap-y-futuras-mejoras)

---

## 📖 Introducción y Objetivos

**D1 · Monitor y Orquestador Defensivo de Resistencia DoS** es una herramienta de ciberseguridad defensiva y auditoría de resiliencia HTTP de nivel industrial. Su propósito principal es planificar, ejecutar, registrar y analizar **pruebas autorizadas de resistencia a la carga** sobre infraestructura propia, mediante la orquestación segura de herramientas legítimas como **k6**, **Locust**, **Apache JMeter** y **wrk/wrk2**.

D1 evalúa de forma controlada:

* **Capacidad de respuesta HTTP** bajo concurrencia creciente.
* **Latencia percentil** (p50, p90, p95, p99) y degradación progresiva.
* **Throughput** (requests por segundo) y estabilidad del servicio.
* **Tasa de errores HTTP** (2xx, 3xx, 4xx, 5xx) y umbrales críticos.
* **Preparación defensiva** del stack tecnológico frente a escenarios de alta demanda.

La solución genera reportes ejecutivos multiformato (Excel, JSON, PDF), checklist de hardening defensivo (Linux, Nginx/Apache, Infraestructura, API) y recomendaciones de mitigación priorizadas, facilitando la toma de decisiones de equipos **DevSecOps**, **SRE**, **Infraestructura**, **QA técnico** y **Auditoría de Ciberseguridad**.

---

## 📋 Alineación con Estándares y Frameworks Defensivos

La herramienta mapea automáticamente hallazgos y recomendaciones con controles de referencia para facilitar auditorías y certificaciones:

| Servicio de D1 | Framework / Estándar | Control / Requisito | Severidad |
| :--- | :--- | :--- | :--- |
| **`target_validator_service.py`** | **OWASP ASVS v4.0.3** | **V1.1.3** — Verificar que exista una lista de aplicaciones autorizadas y un inventario de activos. | **Media** |
| **`test_plan_validator_service.py`** | **NIST SP 800-115** | **CP-TE-2** — Definir alcance, autorización y reglas de compromiso antes de pruebas técnicas. | **Alta** |
| **`metrics_analyzer_service.py`** | **ISO/IEC 27001:2022** | **A.8.12** — Monitoreo de eventos de seguridad de la información y anomalías operativas. | **Alta** |
| **`risk_score_calculator_service.py`** | **OWASP Risk Rating** | **Likelihood x Impact** — Cuantificación de riesgo operativo basada en métricas observables. | **Crítica** |
| **`hardening_checklist_service.py`** | **CIS Controls v8** | **Control 4** — Configuración segura de activos de red y software. | **Alta** |
| **`recommendation_service.py`** | **NIST CSF 2.0** | **RS.AN-1** — Análisis de anomalías y eventos para determinar impacto en operaciones. | **Media** |
| **`k6_script_builder_service.py`** | **RFC 7231** | Uso exclusivo de métodos HTTP seguros y controlados (`GET`, `HEAD`, `OPTIONS`) por defecto. | **Crítica** |

---

## ⚠️ Advertencia Legal y Uso Seguro

> [!CAUTION]
> **PRUEBA DE RESISTENCIA ESTRICTAMENTE AUTORIZADA:** El uso de D1 para generar carga contra sistemas sin la debida autorización explícita y por escrito del propietario del dominio se considera una actividad ilícita en la mayoría de las jurisdicciones. Los desarrolladores no asumen responsabilidad por daños directos o colaterales derivados de un uso indebido de esta herramienta.

### Reglas del Uso Seguro y Defensivo:

* **Infraestructura Propia o Autorizada:** D1 solo debe ejecutarse contra entornos de propiedad del usuario, instancias de QA, staging, laboratorios internos o servicios con permiso explícito documentado.
* **No Implementa Ataques Reales:** D1 **no genera** SYN Flood, UDP Flood, amplificación DNS/NTP, spoofing de IP, paquetes raw ni tráfico malicioso de bajo nivel.
* **No Evasa Protecciones:** No contiene lógica de evasión de WAF, firewall, IDS/IPS ni rate limiting.
* **Modo Dry-Run por Defecto:** La configuración predeterminada es `dry-run`, que valida todo sin generar una sola petición HTTP real.
* **User-Agent Identificable:** Cada petición lleva el encabezado `User-Agent: D1-Resilience-Monitor/1.0 (Defensive Load Test; Authorized QA)` para garantizar trazabilidad.
* **Registro Total:** Toda ejecución queda registrada en logs con timestamp, módulo y severidad.
* **Métodos Destructivos Bloqueados:** `POST`, `PUT`, `PATCH` y `DELETE` están deshabilitados por defecto y requieren una flag explícita de configuración (`allow_write_methods=true`) para ser habilitados.

---

## 🗺️ Mermaid: Arquitectura de Componentes y Flujo de Control

El diseño sigue **Clean Architecture** aplicando **Inversión de Dependencias**, de tal forma que el núcleo lógico (Dominio y Aplicación) no tiene dependencias directas de librerías de infraestructura o presentación:

```mermaid
graph TD
    subgraph Presentacion_Infraestructura [Presentación e Infraestructura Adapters]
        CLI[app/presentation/cli.py]
        JsonReader[app/infrastructure/readers/json_config_reader.py]
        K6Runner[app/infrastructure/runners/k6_runner.py]
        LocustRunner[app/infrastructure/runners/locust_runner.py]
        DryRunRunner[app/infrastructure/runners/dry_run_runner.py]
        ExcelExporter[app/infrastructure/exporters/excel_report_exporter.py]
        JsonExporter[app/infrastructure/exporters/json_report_exporter.py]
        PdfExporter[app/infrastructure/exporters/pdf_report_exporter.py]
        DirMgr[app/infrastructure/filesystem/directory_manager.py]
    end

    subgraph Aplicacion [Lógica de Aplicación - Interfaces y Casos de Uso]
        UseCase[app/application/use_cases/run_resilience_assessment_use_case.py]
        TargetVal[app/application/services/target_validator_service.py]
        PlanVal[app/application/services/test_plan_validator_service.py]
        K6Builder[app/application/services/k6_script_builder_service.py]
        LocustBuilder[app/application/services/locust_config_builder_service.py]
        MetricsAnalyzer[app/application/services/metrics_analyzer_service.py]
        RiskCalc[app/application/services/risk_score_calculator_service.py]
        Hardening[app/application/services/hardening_checklist_service.py]
        Recommend[app/application/services/recommendation_service.py]
        Summary[app/application/services/executive_summary_service.py]
        ConfigReaderInterface[app/application/interfaces/config_reader_interface.py]
        RunnerInterface[app/application/interfaces/load_test_runner_interface.py]
        ExporterInterface[app/application/interfaces/report_exporter_interface.py]
    end

    subgraph Dominio [Capa de Dominio - Entidades y Value Objects]
        Target[app/domain/entities/target.py]
        TestPlan[app/domain/entities/test_plan.py]
        TestResult[app/domain/entities/test_result.py]
        MetricResult[app/domain/entities/metric_result.py]
        SecurityFinding[app/domain/entities/security_finding.py]
        ResilienceReport[app/domain/entities/resilience_report.py]
        TestMode[app/domain/value_objects/test_mode.py]
        RiskLevel[app/domain/value_objects/risk_level.py]
        FindingSeverity[app/domain/value_objects/finding_severity.py]
        DomainExceptions[app/domain/exceptions/domain_exceptions.py]
    end

    CLI --> UseCase
    JsonReader -.->|Implementa| ConfigReaderInterface
    K6Runner -.->|Implementa| RunnerInterface
    LocustRunner -.->|Implementa| RunnerInterface
    DryRunRunner -.->|Implementa| RunnerInterface
    ExcelExporter -.->|Implementa| ExporterInterface
    JsonExporter -.->|Implementa| ExporterInterface
    PdfExporter -.->|Implementa| ExporterInterface

    UseCase --> ConfigReaderInterface
    UseCase --> RunnerInterface
    UseCase --> ExporterInterface
    UseCase --> TargetVal
    UseCase --> PlanVal
    UseCase --> K6Builder
    UseCase --> LocustBuilder
    UseCase --> MetricsAnalyzer
    UseCase --> RiskCalc
    UseCase --> Hardening
    UseCase --> Recommend
    UseCase --> Summary
    UseCase --> DirMgr

    UseCase --> Target
    UseCase --> TestPlan
    UseCase --> TestResult
    UseCase --> MetricResult
    UseCase --> SecurityFinding
    UseCase --> ResilienceReport
    ResilienceReport --> TestResult
    TestResult --> MetricResult
    TestResult --> SecurityFinding
    SecurityFinding --> FindingSeverity
    TestPlan --> TestMode
    TestResult --> RiskLevel
```

---

## 🏗️ Estructura Física del Proyecto

```
dos_resilience_monitor/
│
├── app/
│   ├── main.py                          # Bootloader e inicio de la CLI (sin lógica de negocio).
│   │
│   ├── config/
│   │   └── settings.py                  # Aprovisionamiento de rutas, límites de seguridad, timeouts y pesos de scoring.
│   │
│   ├── domain/                          # Capa de Dominio (Puro, sin dependencias externas)
│   │   ├── entities/
│   │   │   ├── target.py                # Objetivo autorizado: URL, entorno, límites de VUs y duración.
│   │   │   ├── test_plan.py             # Configuración de la prueba: herramienta, modo, endpoint, umbrales.
│   │   │   ├── test_result.py           # Resultado de la ejecución: métricas, hallazgos, score y nivel de riesgo.
│   │   │   ├── metric_result.py         # Métrica individual: nombre, valor, umbral, estado y observación.
│   │   │   ├── security_finding.py      # Hallazgo de seguridad/rendimiento: severidad, evidencia y recomendación.
│   │   │   └── resilience_report.py     # Reporte unificado completo con metadatos, checklist y errores.
│   │   │
│   │   ├── value_objects/
│   │   │   ├── test_mode.py             # Enum: dry-run, k6, locust, analysis-only.
│   │   │   ├── supported_tool.py        # Enum: k6, locust, jmeter, wrk, wrk2.
│   │   │   ├── risk_level.py            # Enum: Bajo, Medio, Alto, Crítico.
│   │   │   └── finding_severity.py      # Enum: Info, Bajo, Medio, Alto, Crítico.
│   │   │
│   │   └── exceptions/
│   │       └── domain_exceptions.py     # Excepciones propias: UnauthorizedTargetError, LimitExceededError, ValidationError, ToolNotInstalledError.
│   │
│   ├── application/                     # Capa de Aplicación (Lógica de Negocio y Servicios)
│   │   ├── use_cases/
│   │   │   └── run_resilience_assessment_use_case.py  # Coordinador principal del flujo completo.
│   │   │
│   │   ├── services/                    # Motores lógicos aislados por responsabilidad única (SOLID)
│   │   │   ├── target_validator_service.py
│   │   │   ├── test_plan_validator_service.py
│   │   │   ├── k6_script_builder_service.py
│   │   │   ├── locust_config_builder_service.py
│   │   │   ├── test_result_parser_service.py
│   │   │   ├── metrics_analyzer_service.py
│   │   │   ├── risk_score_calculator_service.py
│   │   │   ├── hardening_checklist_service.py
│   │   │   ├── recommendation_service.py
│   │   │   └── executive_summary_service.py
│   │   │
│   │   └── interfaces/                  # Contratos abstractos (Inversión de Dependencias)
│   │       ├── config_reader_interface.py
│   │       ├── load_test_runner_interface.py
│   │       └── report_exporter_interface.py
│   │
│   ├── infrastructure/                  # Capa de Adaptadores e Implementaciones Externas
│   │   ├── readers/
│   │   │   ├── json_config_reader.py    # Lector de targets.json, test_plan.json y hardening_checklist.json.
│   │   │   └── result_file_reader.py    # Lector de resultados previos para modo análisis.
│   │   │
│   │   ├── runners/
│   │   │   ├── k6_runner.py             # Ejecutor seguro de k6 vía subprocess (sin shell=True).
│   │   │   ├── locust_runner.py         # Ejecutor seguro de Locust vía subprocess (sin shell=True).
│   │   │   └── dry_run_runner.py        # Runner de validación sin generar tráfico de red.
│   │   │
│   │   ├── exporters/
│   │   │   ├── excel_report_exporter.py # Generador premium Excel multihidra con openpyxl.
│   │   │   ├── json_report_exporter.py  # Serializador JSON estructurado y legible.
│   │   │   └── pdf_report_exporter.py   # Generador de PDF ejecutivo profesional con reportlab.
│   │   │
│   │   └── filesystem/
│   │       └── directory_manager.py     # Inicializador lógico de carpetas de entrada/salida y archivos de ejemplo.
│   │
│   ├── presentation/
│   │   └── cli.py                       # Interfaz de línea de comandos con Typer y Rich (tablas, paneles, colores).
│   │
│   └── shared/                          # Utilidades reutilizables transversales
│       ├── logger.py                    # Configuración centralizada de logging.
│       ├── constants.py                 # Límites de seguridad, herramientas permitidas, pesos de scoring.
│       ├── filename_utils.py            # Generador de nombres únicos para reportes.
│       ├── date_utils.py                # Parsing de duraciones (2m, 30s) y formateo de fechas.
│       └── command_utils.py             # Validación segura de comandos del sistema (sin shell=True).
│
├── tests/                               # Suite de Pruebas Automatizadas
│   ├── unit/
│   │   ├── test_target_validator.py
│   │   ├── test_test_plan_validator.py
│   │   ├── test_metrics_analyzer.py
│   │   ├── test_risk_score_calculator.py
│   │   ├── test_hardening_checklist.py
│   │   └── test_recommendation_service.py
│   │
│   └── integration/
│       └── test_resilience_assessment_flow.py
│
├── datos_entrada/                       # Carpeta de configuración de entrada
│   ├── .gitkeep
│   ├── targets.json                     # Lista de targets autorizados con límites de seguridad.
│   ├── test_plan.json                   # Plan de prueba a ejecutar.
│   └── hardening_checklist.json         # Checklist defensivo de hardening por área.
│
├── datos_salida/                        # Carpeta de reportes generados
│   └── .gitkeep
│
├── requirements.txt                     # Dependencias de producción (typer, rich, pandas, openpyxl, pydantic, reportlab).
├── requirements-dev.txt                 # Dependencias de desarrollo (pytest, pytest-cov, ruff).
├── pyproject.toml                       # Configuración de build, ruff, pytest y metadata del proyecto.
├── .gitignore                           # Exclusiones de control de versiones.
└── README.md                            # Este archivo.
```

---

## 🛠️ Instalación y Aprovisionamiento

### Requisitos del Sistema

* **Python 3.11 o superior** (probado en Python 3.13).
* Administrador de dependencias `pip`.
* (Opcional) **k6** instalado en PATH para ejecución real con k6.
* (Opcional) **Locust** instalado en PATH para ejecución real con Locust.

### Configuración del Entorno de Ejecución

1. **Descargar el código** en su directorio local de trabajo.

2. **Crear y activar el entorno virtual aislado:**

   * **Microsoft Windows (PowerShell / CMD):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\activate
     ```
   * **GNU/Linux / macOS:**
     ```bash
     python -m venv venv
     source venv/bin/activate
     ```

3. **Instalación Automática de Dependencias:**
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

4. **Verificación de la Instalación:**
   ```bash
   python -c "from app.main import main; print('D1 instalado correctamente')"
   ```

---

## 🚀 Guía de Operación

### 1. Configurar Objetivos Autorizados

D1 aprovisionará automáticamente los archivos de ejemplo en `datos_entrada/` si no existen.

Edite `datos_entrada/targets.json` para definir los servicios permitidos y sus límites de seguridad:

```json
[
  {
    "name": "API QA",
    "base_url": "https://qa-api.empresa.com",
    "environment": "qa",
    "authorized": true,
    "owner": "Equipo DevSecOps",
    "max_vus": 100,
    "max_duration_minutes": 10
  },
  {
    "name": "API Produccion",
    "base_url": "https://api.empresa.com",
    "environment": "production",
    "authorized": false,
    "owner": "Equipo Plataforma",
    "max_vus": 0,
    "max_duration_minutes": 0
  }
]
```

### 2. Definir el Plan de Prueba

Edite `datos_entrada/test_plan.json` para configurar la ejecución:

```json
{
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
  "thresholds": {
    "p95_ms": 800,
    "error_rate_percent": 2
  }
}
```

> **Nota de seguridad:** `mode` por defecto es `dry-run`. Para ejecutar carga real con `k6` o `locust`, instale la herramienta correspondiente y cambie `"mode"` a `"k6"` o `"locust"`.

### 3. Ejecutar el Monitor

#### Modo Validación (sin tráfico)
```bash
python -m app.main validate
```

#### Modo Dry-Run (validación completa sin tráfico)
```bash
python -m app.main run --mode dry-run
```

#### Modo k6 (requiere k6 instalado)
```bash
python -m app.main run --mode k6 --tool k6
```

#### Modo Locust (requiere Locust instalado)
```bash
python -m app.main run --mode locust --tool locust
```

#### Modo Análisis de Resultados Previos
```bash
python -m app.main analyze
```

#### Generación de Reportes Desde Datos Existentes
```bash
python -m app.main report
```

### 4. Salida de Consola (Rich Interactive Dashboard)

La interfaz CLI entrega métricas en tiempo real con tablas, paneles y colores diferenciados por severidad:

```
+-----------------------------------------------------------------------------+
| D1 - Ejecucion de Prueba de Resiliencia                                     |
+-----------------------------------------------------------------------------+
2026-05-31 22:24:25 | d1_monitor | INFO     | Creando carpetas de entrada y salida si no existen...
2026-05-31 22:24:25 | d1_monitor | INFO     | Leyendo targets autorizados...
2026-05-31 22:24:25 | d1_monitor | INFO     | Validando target: API QA
2026-05-31 22:24:25 | d1_monitor | INFO     | Target validado correctamente: API QA
2026-05-31 22:24:25 | d1_monitor | INFO     | Plan de prueba validado correctamente
2026-05-31 22:24:25 | d1_monitor | INFO     | Modo dry-run activo: no se generara trafico
2026-05-31 22:24:25 | d1_monitor | INFO     | Analizando resultados...
2026-05-31 22:24:25 | d1_monitor | INFO     | Calculando riesgo operativo...
2026-05-31 22:24:25 | d1_monitor | INFO     | Score calculado: 0, Nivel: Bajo
2026-05-31 22:24:25 | d1_monitor | INFO     | Generando reporte Excel...
2026-05-31 22:24:25 | d1_monitor | INFO     | Generando reporte JSON...
2026-05-31 22:24:25 | d1_monitor | INFO     | Generando reporte PDF...
2026-05-31 22:24:25 | d1_monitor | INFO     | Proceso finalizado. Reportes generados en datos_salida/

============================================================
RESUMEN EJECUTIVO - D1 Resilience Monitor
============================================================
Target         : API QA
Herramienta    : k6
Modo           : dry-run
Total Requests : 0
Error Rate     : 0.00%
Latencia p95   : 0.00 ms
RPS            : 0.00
Score Riesgo   : 0/100
Nivel Riesgo   : Bajo
------------------------------------------------------------
Hallazgos      : 0
Sin hallazgos criticos detectados.
============================================================

Configuracion validada correctamente.
```

---

## 📊 Detalle y Mapeo de Reportes (Excel Multihidra)

El reporte en formato Microsoft Excel (`.xlsx`) cuenta con **6 hojas diferenciadas y autoformateadas** de manera automática:

```
[ dos_resilience_report.xlsx ]
  ├── 📈 1. Resumen              --> Vista ejecutiva: target, entorno, herramienta, modo, requests, error rate, p95, score, nivel de riesgo, fecha.
  ├── 📋 2. Métricas             --> Detalle de cada métrica: nombre, valor, umbral, estado (OK/WARN/CRITICAL), observación.
  ├── 🛡️  3. Hallazgos          --> Lista de hallazgos detectados: categoría, severidad, título, descripción, evidencia, impacto, recomendación.
  ├── ✅ 4. Hardening Checklist --> Checklist defensivo: área, control, valor esperado, valor actual, estado (CUMPLE/NO_CUMPLE/PENDIENTE), recomendación.
  ├── 📝 5. Recomendaciones     --> Plan de mitigación: prioridad, área, recomendación concreta, beneficio esperado.
  └── 🛑 6. Errores             --> Log de errores ocurridos durante la ejecución: módulo, tipo, mensaje, fecha.
```

### Detalle de Columnas por Hoja:

1. **Resumen:** `target`, `environment`, `tool_used`, `mode`, `total_requests`, `error_rate`, `p95_latency_ms`, `risk_score`, `risk_level`, `result_status`, `fecha_analisis`.
2. **Métricas:** `metric_name`, `value`, `threshold`, `status`, `observation`.
3. **Hallazgos:** `category`, `severity`, `title`, `description`, `evidence`, `impact`, `recommendation`.
4. **Hardening Checklist:** `area`, `control`, `expected_value`, `current_value`, `status`, `recommendation`.
5. **Recomendaciones:** `priority`, `area`, `recommendation`, `expected_benefit`.
6. **Errores:** `module`, `error_type`, `error_message`, `fecha`.

Además, se generan automáticamente:

* `dos_resilience_report.json` — Reporte completo en JSON estructurado y legible.
* `dos_resilience_report.pdf` — PDF ejecutivo con portada profesional, tablas formateadas, métricas principales y recomendaciones priorizadas.

Si los archivos ya existen, D1 genera versiones secuenciales (`_1`, `_2`, etc.) sin sobrescribir datos históricos.

---

## 📊 Fórmula de Riesgo y Scoring Ponderado

El motor calcula un **score de riesgo operativo** entre **0 y 100** por prueba, mapeando las métricas observadas a niveles de riesgo cualitativos:

```
Riesgo = Mínimo( 100, Máximo(Score_por_ErrorRate, Score_por_Latencia, Score_por_5xx, Score_por_Degradación) )
```

### Mapeo de Puntuación por Condición:

| Condición Observada | Score Asignado |
| :--- | :--- |
| Error rate > 20% | 90 |
| p95 > 3000 ms | 80 |
| Respuestas 5xx constantes (> 0% del total) | 85 |
| Caída total del servicio (error rate 100%) | 100 |
| Degradación progresiva alta (drop RPS > 50%) | 75 |
| p95 > 1500 ms | 50 |
| p95 > 800 ms | 25 |
| Error rate > 5% | 25 |
| Error rate > 1% | 10 |
| Comportamiento estable (sin anomalías) | 0 |

### Clasificación de Nivel de Riesgo:

| Rango | Nivel | Color Indicativo |
| :--- | :--- | :--- |
| **0 - 20** | 🟢 **Bajo (LOW)** | Todo dentro de parámetros normales. |
| **21 - 50** | 🟡 **Medio (MEDIUM)** | Latencia moderada o tasa de error baja; requiere monitoreo. |
| **51 - 75** | 🔶 **Alto (HIGH)** | Degradación visible, p95 elevado o error rate significativo; requiere acción. |
| **76 - 100** | 🛑 **Crítico (CRITICAL)** | Caída parcial/total, 5xx constantes o error rate muy alto; requiere intervención inmediata. |

---

## 🤖 Integración en DevSecOps (CI/CD Pipeline)

Para automatizar la validación de resiliencia en cada despliegue, integre D1 en su pipeline de **GitHub Actions** agregando el siguiente archivo `.github/workflows/d1-resilience-scan.yml` en la raíz de su repositorio:

```yaml
name: D1 Resilience Security Scan

on:
  push:
    branches: [ main, develop, staging ]
  pull_request:
    branches: [ main ]
  schedule:
    # Ejecutar auditoría de resistencia todos los lunes a las 02:00 UTC
    - cron: '0 2 * * 1'

jobs:
  resilience-audit:
    runs-on: ubuntu-latest

    steps:
    - name: Checkout Code
      uses: actions/checkout@v4

    - name: Set up Python
      uses: actions/setup-python@v5
      with:
        python-version: '3.11'
        cache: 'pip'

    - name: Install Dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt

    - name: Run Test Suite
      run: |
        python -m pytest

    - name: Run D1 Resilience Monitor (Dry-Run)
      run: |
        # Validación de configuración sin generar tráfico real
        python -m app.main validate

    - name: Upload Resilience Reports
      uses: actions/upload-artifact@v4
      with:
        name: d1-resilience-reports
        path: |
          datos_salida/dos_resilience_report*.xlsx
          datos_salida/dos_resilience_report*.json
          datos_salida/dos_resilience_report*.pdf
```

---

## ⚙️ Guía de Extensibilidad (Añadir Herramientas en 5 Minutos)

El diseño modular de D1 permite extender el soporte a nuevas herramientas de prueba de carga legítimas de forma rápida. Siga este ejemplo para añadir soporte para **wrk**:

### 1. Crear el Servicio Constructor de Configuración

Cree `app/application/services/wrk_config_builder_service.py`:

```python
from pathlib import Path
from app.domain.entities.target import Target
from app.domain.entities.test_plan import TestPlan

class WrkConfigBuilderService:
    def build(self, test_plan: TestPlan, target: Target, output_path: Path) -> Path:
        url = f"{target.base_url.rstrip('/')}/{test_plan.endpoint.lstrip('/')}"
        threads = max(1, test_plan.vus // 4)
        config = f"-t{threads} -c{test_plan.vus} -d{test_plan.duration} --latency {url}"
        output_path.write_text(config, encoding="utf-8")
        return output_path
```

### 2. Crear el Runner

Cree `app/infrastructure/runners/wrk_runner.py` implementando `LoadTestRunnerInterface`:

```python
from app.application.interfaces.load_test_runner_interface import LoadTestRunnerInterface
from app.infrastructure.runners.dry_run_runner import DryRunRunner
from app.shared.command_utils import is_command_available

class WrkRunner(LoadTestRunnerInterface):
    def __init__(self, dry_run_fallback: bool = True):
        self._dry_run_fallback = dry_run_fallback

    def is_available(self) -> bool:
        return is_command_available("wrk")

    def run(self, test_plan, target):
        if not self.is_available():
            if self._dry_run_fallback:
                return DryRunRunner().run(test_plan, target)
            raise ToolNotInstalledError("wrk no encontrado")
        # Lógica de ejecución con subprocess...
```

### 3. Registrar en el Caso de Uso y CLI

Inyecte `WrkRunner` en `RunResilienceAssessmentUseCase` y actualice la CLI para aceptar `--tool wrk`.

---

## 🪵 Resolución de Problemas (Troubleshooting)

### 1. Error de Codificación `charmap` en Consola de Windows

* **Causa:** La consola CMD/PowerShell heredada no utiliza codificación UTF-8 y puede fallar al renderizar caracteres especiales de Rich.
* **Solución:** Fuerce la consola a UTF-8 antes de ejecutar:
  ```powershell
  chcp 65001
  python -m app.main validate
  ```

### 2. Error `ModuleNotFoundError: No module named 'typer'`

* **Causa:** Las dependencias no están instaladas o el entorno virtual no está activado.
* **Solución:** Active el entorno virtual y reinstale:
  ```bash
  pip install -r requirements.txt
  ```

### 3. `ToolNotInstalledError: k6 no esta instalado`

* **Causa:** Se solicitó el modo `k6` pero el binario `k6` no está en el PATH del sistema.
* **Solución:**
  * Descargue e instale k6 desde [https://k6.io/docs/get-started/installation/](https://k6.io/docs/get-started/installation/).
  * Verifique con `k6 version`.
  * Alternativamente, el sistema usa automáticamente `dry-run` como fallback si `dry_run_fallback=True`.

### 4. `LimitExceededError: Concurrencia excede el maximo permitido`

* **Causa:** El plan de prueba solicita más VUs o más duración de lo configurado en `targets.json` para ese target.
* **Solución:** Ajuste los valores de `vus` o `duration` en `datos_entrada/test_plan.json` para que estén dentro de los límites del target, o aumente los límites en `datos_entrada/targets.json` si es seguro hacerlo.

### 5. `UnauthorizedTargetError: no esta autorizado`

* **Causa:** El target existe pero tiene `"authorized": false`.
* **Solución:** Cambie `"authorized"` a `true` en `datos_entrada/targets.json` solo si el entorno es propio y está autorizado para pruebas.

### 6. Excepción `NameError` o Imports No Resueltos

* **Causa:** Python no encuentra el paquete `app` porque el directorio raíz no está en `PYTHONPATH`.
* **Solución:** Ejecute siempre desde la raíz del proyecto usando la bandera `-m`:
  ```bash
  python -m app.main validate
  ```

---

## 🧪 Suite de Pruebas y Aseguramiento

D1 cuenta con una suite completa de **29 tests unitarios e integrados** ejecutados mediante `pytest`:

### Ejecución de Tests en Modo Verboso

```bash
python -m pytest -v
```

### Ejecución con Cobertura

```bash
python -m pytest --cov=app --cov-report=term-missing
```

### Linter y Formato de Código

```bash
# Linting
python -m ruff check .

# Formato automático
python -m ruff format .
```

### Tests Implementados

| Suite | Tests | Descripción |
| :--- | :--- | :--- |
| `test_target_validator.py` | 4 | Autorización, existencia, validación de URL. |
| `test_test_plan_validator.py` | 6 | Límites de VUs, duración, métodos HTTP bloqueados, herramientas soportadas. |
| `test_metrics_analyzer.py` | 4 | Detección de latencia p95 excedida, error rate, 5xx, degradación progresiva. |
| `test_risk_score_calculator.py` | 5 | Score 0 (estable), score alto por error rate, latencia crítica, 5xx, latencia media. |
| `test_hardening_checklist.py` | 3 | Generación de checklist, evaluación de cumplimiento, detección de incumplimiento. |
| `test_recommendation_service.py` | 3 | Mapeo de hallazgos a recomendaciones, recomendación general por defecto. |
| `test_resilience_assessment_flow.py` | 4 | Creación de carpetas, archivos de ejemplo, dry-run sin tráfico, generación de reportes. |

**Total: 29 tests — 100% pasados.**

---

## 🗺️ Roadmap y Futuras Mejoras

| Feature | Prioridad | Descripción |
| :--- | :--- | :--- |
| **Integración JMeter** | Alta | Soporte nativo para ejecutar planes de prueba `.jmx`. |
| **Integración wrk/wrk2** | Alta | Soporte para benchmark HTTP de alta precisión. |
| **Dashboard Web** | Media | Interfaz web con Streamlit o FastAPI para visualización de métricas históricas. |
| **API REST** | Media | Exponer endpoints para ejecutar pruebas y consultar reportes vía HTTP. |
| **Historial de Pruebas** | Media | Comparación temporal entre ejecuciones y detección de tendencias de degradación. |
| **Alertas (Email/Slack/Teams)** | Media | Notificaciones automáticas cuando el score de riesgo supere un umbral configurable. |
| **Integración CI/CD Nativa** | Baja | Plugins oficiales para GitHub Actions, GitLab CI y Azure DevOps. |
| **Exportación a Prometheus/Grafana** | Baja | Métricas expuestas en formato `/metrics` para monitoreo centralizado. |
| **Baselines de Rendimiento** | Baja | Establecer líneas base por ambiente y detectar regresiones automáticamente. |
| **Comparación Entre Ejecuciones** | Baja | Diff automatizado entre dos reportes para evaluar mejoras o degradaciones. |

---

## 📄 Licencia y Responsabilidad

Este proyecto se proporciona con fines **educativos, defensivos y de auditoría interna**. El uso indebido, la ejecución contra sistemas sin autorización o la omisión de las advertencias de seguridad es responsabilidad exclusiva del usuario. Consulte siempre a su equipo legal y de ciberseguridad antes de ejecutar pruebas de carga en cualquier entorno.

---

**D1 · Monitor y Orquestador Defensivo de Resistencia DoS**
*Construido para defender, no para atacar.*
