"""Punto de entrada principal del proyecto D1.

Inicializa dependencias y delega la ejecucion a la CLI.
No contiene logica de negocio.
"""

from app.presentation.cli import app


def main() -> None:
    """Funcion principal que arranca la aplicacion."""
    app()


if __name__ == "__main__":
    main()
