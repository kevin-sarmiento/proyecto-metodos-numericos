"""
Metodo de la Secante
--------------------
Aproxima una raiz de f(x)=0 usando dos aproximaciones iniciales.
"""

from typing import Callable, Dict, List
from utils.validaciones import validar_tolerancia, validar_iteraciones, detectar_divergencia


def secante(
    f: Callable[[float], float],
    x0: float,
    x1: float,
    tol: float,
    max_iter: int
) -> Dict[str, object]:
    """
    Aplica el metodo de la secante.

    Args:
        f: Funcion f(x)
        x0: Primera aproximacion inicial
        x1: Segunda aproximacion inicial
        tol: Tolerancia
        max_iter: Numero maximo de iteraciones

    Returns:
        dict con raiz, convergio, iteraciones
    """

    validar_tolerancia(tol)
    validar_iteraciones(max_iter)

    tabla: List[Dict[str, float]] = []

    for n in range(1, max_iter + 1):

        fx0 = f(x0)
        fx1 = f(x1)

        # evitar division por cero
        if fx1 - fx0 == 0:
            raise ZeroDivisionError("Division por cero en metodo de la secante")

        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)

        error_abs = abs(x2 - x1)
        error_rel = error_abs / abs(x2) if x2 != 0 else 0.0

        tabla.append({
            "n": n,
            "xn": x1,
            "fx": fx1,
            "ea": error_abs,
            "er": error_rel,
        })

        if error_abs < tol:
            return {
                "raiz": x2,
                "convergio": True,
                "iteraciones": tabla
            }

        detectar_divergencia(x2)

        x0, x1 = x1, x2

    return {
        "raiz": x1,
        "convergio": False,
        "iteraciones": tabla
    }