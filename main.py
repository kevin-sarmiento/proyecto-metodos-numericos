"""
main.py
-------

Punto de entrada oficial del proyecto de Métodos Numéricos.

Responsabilidades:
- Iniciar la aplicación gráfica
- Manejar errores globales
- Evitar cierres silenciosos
"""

import sys
import traceback
from tkinter import messagebox

from interfaz.gui_principal import iniciar_app


def main() -> None:
    """
    Ejecuta la aplicación principal manejando errores fatales.
    """

    try:
        iniciar_app()

    except Exception as exc:  # error inesperado
        error_msg = (
            "Ha ocurrido un error fatal en la aplicación.\n\n"
            "Detalles técnicos:\n"
            f"{exc}"
        )

        # mostrar ventana de error al usuario
        try:
            messagebox.showerror("Error fatal", error_msg)
        except Exception:
            # si tkinter falla, al menos imprimir
            print(error_msg)

        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()