"""
Metodo de Punto Fijo
--------------------
Resuelve x = g(x) iterativamente.
"""

from typing import Callable, Dict, List
from utils.validaciones import validar_tolerancia, validar_iteraciones, detectar_divergencia


def punto_fijo(
    g: Callable[[float], float],
    x0: float,
    tol: float,
    max_iter: int
) -> Dict[str, object]:
    """
    Aplica el metodo de iteracion de punto fijo.

    Args:
        g: Funcion g(x)
        x0: Valor inicial
        tol: Tolerancia
        max_iter: Numero maximo de iteraciones

    Returns:
        dict con raiz, convergio, iteraciones
    """

    validar_tolerancia(tol)
    validar_iteraciones(max_iter)

    tabla: List[Dict[str, float]] = []
    x = x0

    for n in range(1, max_iter + 1):

        x1 = g(x)

        error_abs = abs(x1 - x)
        error_rel = error_abs / abs(x1) if x1 != 0 else 0.0

        # en punto fijo: f(x)=g(x)-x
        fx = g(x) - x

        tabla.append({
            "n": n,
            "xn": x,
            "fx": fx,
            "ea": error_abs,
            "er": error_rel,
        })

        if error_abs < tol:
            return {
                "raiz": x1,
                "convergio": True,
                "iteraciones": tabla
            }

        detectar_divergencia(x1)

        x = x1

    return {
        "raiz": x,
        "convergio": False,
        "iteraciones": tabla
    }