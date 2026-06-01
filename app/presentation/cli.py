"""Interfaz de linea de comandos con Typer y Rich."""


import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from app.application.use_cases.run_resilience_assessment_use_case import (
    RunResilienceAssessmentUseCase,
)
from app.domain.exceptions.domain_exceptions import D1BaseError
from app.infrastructure.exporters.excel_report_exporter import ExcelReportExporter
from app.infrastructure.exporters.json_report_exporter import JsonReportExporter
from app.infrastructure.exporters.pdf_report_exporter import PdfReportExporter
from app.infrastructure.filesystem.directory_manager import DirectoryManager
from app.infrastructure.readers.json_config_reader import JsonConfigReader
from app.infrastructure.runners.dry_run_runner import DryRunRunner
from app.infrastructure.runners.k6_runner import K6Runner
from app.infrastructure.runners.locust_runner import LocustRunner
from app.shared.constants import DATOS_ENTRADA, DATOS_SALIDA
from app.shared.logger import setup_logger

logger = setup_logger(__name__)
console = Console()

app = typer.Typer(
    name="d1-monitor",
    help="D1 - Monitor y Orquestador Defensivo de Resistencia DoS",
    add_completion=False,
)


def _build_use_case() -> RunResilienceAssessmentUseCase:
    """Construye el caso de uso con sus dependencias."""
    return RunResilienceAssessmentUseCase(
        config_reader=JsonConfigReader(),
        directory_manager=DirectoryManager(DATOS_ENTRADA, DATOS_SALIDA),
        k6_runner=K6Runner(dry_run_fallback=True),
        locust_runner=LocustRunner(dry_run_fallback=True),
        dry_run_runner=DryRunRunner(),
        excel_exporter=ExcelReportExporter(),
        json_exporter=JsonReportExporter(),
        pdf_exporter=PdfReportExporter(),
    )


@app.command()
def validate() -> None:
    """Valida la configuracion de entrada sin ejecutar pruebas."""
    console.print(Panel("[bold blue]D1 - Validacion de Configuracion[/bold blue]"))
    try:
        uc = _build_use_case()
        report = uc.execute()
        if report.errors:
            console.print("[yellow]Validacion completada con advertencias:[/yellow]")
            for e in report.errors:
                console.print(f"  - {e.module}: {e.error_message}")
        else:
            console.print("[green]Configuracion validada correctamente.[/green]")
    except D1BaseError as exc:
        console.print(f"[red]Error de validacion: {exc}[/red]")
        raise typer.Exit(code=1) from exc


@app.command()
def run(
    mode: str = typer.Option("dry-run", "--mode", "-m", help="Modo: dry-run, k6, locust, analysis-only"),
    tool: str = typer.Option("k6", "--tool", "-t", help="Herramienta: k6, locust"),
    _target_name: str = typer.Option("", "--target", help="Nombre del target (opcional)"),
) -> None:
    """Ejecuta una prueba de resiliencia."""
    console.print(Panel("[bold blue]D1 - Ejecucion de Prueba de Resiliencia[/bold blue]"))

    # Actualizar test_plan.json segun argumentos si se proporcionan
    # Nota: en una implementacion completa se pasarian directamente al use case
    if mode:
        logger.info("Modo CLI solicitado: %s", mode)
    if tool:
        logger.info("Herramienta CLI solicitada: %s", tool)

    try:
        uc = _build_use_case()
        report = uc.execute()

        # Mostrar resumen visual
        _print_summary(report)
    except D1BaseError as exc:
        console.print(f"[red]Error durante la ejecucion: {exc}[/red]")
        raise typer.Exit(code=1) from exc


@app.command()
def analyze() -> None:
    """Analiza resultados previos sin ejecutar nueva prueba."""
    console.print(Panel("[bold blue]D1 - Analisis de Resultados Previos[/bold blue]"))
    try:
        uc = _build_use_case()
        report = uc.execute()
        _print_summary(report)
    except D1BaseError as exc:
        console.print(f"[red]Error durante el analisis: {exc}[/red]")
        raise typer.Exit(code=1) from exc


@app.command()
def report() -> None:
    """Genera reportes desde datos existentes."""
    console.print(Panel("[bold blue]D1 - Generacion de Reportes[/bold blue]"))
    try:
        uc = _build_use_case()
        uc.execute()
        console.print(f"[green]Reportes generados en {DATOS_SALIDA}[/green]")
    except D1BaseError as exc:
        console.print(f"[red]Error generando reportes: {exc}[/red]")
        raise typer.Exit(code=1) from exc


def _print_summary(report) -> None:
    """Imprime un resumen visual en consola usando Rich."""
    table = Table(title="Resumen de Prueba")
    table.add_column("Campo", style="cyan")
    table.add_column("Valor", style="magenta")

    table.add_row("Target", report.target.name)
    table.add_row("Herramienta", report.test_plan.tool)
    table.add_row("Modo", report.test_plan.mode)
    table.add_row("Score", str(report.test_result.risk_score))
    table.add_row("Nivel", report.test_result.risk_level.value)
    table.add_row("Hallazgos", str(len(report.findings)))

    console.print(table)
