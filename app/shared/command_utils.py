"""Utilidades para validacion y ejecucion segura de comandos."""

import shutil
import subprocess


def is_command_available(command: str) -> bool:
    """Verifica si un comando esta disponible en el PATH.

    Args:
        command: Nombre del comando (ej: 'k6', 'locust').

    Returns:
        True si esta disponible, False en caso contrario.
    """
    return shutil.which(command) is not None


def run_command(
    args: list[str],
    timeout: int | None = None,
    capture_output: bool = True,
) -> subprocess.CompletedProcess:
    """Ejecuta un comando de forma segura sin shell=True.

    Args:
        args: Lista de argumentos del comando.
        timeout: Timeout en segundos.
        capture_output: Si True, captura stdout y stderr.

    Returns:
        CompletedProcess con el resultado.

    Raises:
        subprocess.CalledProcessError: Si el comando retorna codigo de error.
        FileNotFoundError: Si el comando no existe.
    """
    return subprocess.run(
        args,
        capture_output=capture_output,
        text=True,
        check=False,
        timeout=timeout,
        shell=False,
    )


def get_command_version(command: str) -> str | None:
    """Obtiene la version de un comando si es posible.

    Args:
        command: Nombre del comando.

    Returns:
        String con la version o None si no se puede obtener.
    """
    if not is_command_available(command):
        return None
    try:
        result = run_command([command, "version"], timeout=10)
        if result.returncode == 0 and result.stdout:
            return result.stdout.strip().splitlines()[0]
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    return None
