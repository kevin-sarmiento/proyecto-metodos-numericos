"""
Metodo de la Falsa Posicion (Regula Falsi)
-----------------------------------------
Encuentra una raiz de f(x)=0 usando la interseccion de la secante con el eje x.
"""

from typing import Callable, Dict, List
from utils.validaciones import validar_intervalo, validar_tolerancia, validar_iteraciones


def falsa_posicion(
    f: Callable[[float], float],
    a: float,
    b: float,
    tol: float,
    max_iter: int
) -> Dict[str, object]:
    """
    Aplica el metodo de la falsa posicion para aproximar una raiz.

    Args:
        f: Funcion continua f(x)
        a: Extremo izquierdo del intervalo
        b: Extremo derecho del intervalo
        tol: Tolerancia de error
        max_iter: Numero maximo de iteraciones

    Returns:
        dict:
            raiz (float)
            convergio (bool)
            iteraciones (List[Dict])
    """

    # ================= VALIDACIONES =================
    validar_intervalo(f, a, b)
    validar_tolerancia(tol)
    validar_iteraciones(max_iter)

    fa = f(a)
    fb = f(b)

    tabla: List[Dict[str, float]] = []
    c_prev = a

    # ================= ITERACIONES =================
    for n in range(1, max_iter + 1):

        # evitar division por cero
        if fb - fa == 0:
            raise ZeroDivisionError("Division por cero en falsa posicion (fb - fa = 0)")

        # formula regula falsi
        c = b - fb * (b - a) / (fb - fa)
        fc = f(c)

        error_abs = abs(c - c_prev)
        error_rel = error_abs / abs(c) if c != 0 else 0.0

        tabla.append({
            "n": n,
            "xn": c,
            "fx": fc,
            "ea": error_abs,
            "er": error_rel,
        })

        # ----- criterio de parada -----
        if abs(fc) < tol or error_abs < tol:
            return {
                "raiz": c,
                "convergio": True,
                "iteraciones": tabla
            }

        # ----- actualizar intervalo SIN recalcular -----
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

        c_prev = c

    # ================= NO CONVERGE =================
    return {
        "raiz": c,
        "convergio": False,
        "iteraciones": tabla
    }