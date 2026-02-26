"""
Metodo de Newton-Raphson
------------------------
Aproxima una raiz de f(x)=0 usando la recta tangente.
"""

from typing import Callable, Dict, List
from utils.validaciones import validar_tolerancia, validar_iteraciones, validar_derivada, detectar_divergencia


def newton(
    f: Callable[[float], float],
    df: Callable[[float], float],
    x0: float,
    tol: float,
    max_iter: int
) -> Dict[str, object]:
    """
    Aplica el metodo de Newton-Raphson.

    Args:
        f: Funcion f(x)
        df: Derivada f'(x)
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

        fx = f(x)
        dfx = df(x)

        validar_derivada(df, x)

        x1 = x - fx / dfx

        error_abs = abs(x1 - x)
        error_rel = error_abs / abs(x1) if x1 != 0 else 0.0

        tabla.append({
            "n": n,
            "xn": x,
            "fx": fx,
            "dfx": dfx,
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