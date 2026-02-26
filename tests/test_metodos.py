"""
Pruebas unitarias de los métodos numéricos
Ejecutar con:
pytest -v
"""

import math
from metodos.biseccion import biseccion
from metodos.falsa_posicion import falsa_posicion
from metodos.punto_fijo import punto_fijo
from metodos.newton import newton
from metodos.secante import secante

from funciones.definiciones import (
    T_lambda, E, g, T_threads, dT_threads, P
)

# tolerancias del proyecto
TOL_BISECCION = 1e-6
TOL_FP = 1e-7
TOL_PF = 1e-8
TOL_NEWTON = 1e-10
TOL_SECANTE = 1e-9


def test_biseccion():
    res = biseccion(T_lambda, 0.5, 2.5, TOL_BISECCION, 100)

    assert res["convergio"] is True
    assert abs(T_lambda(res["raiz"])) < 1e-6


def test_falsa_posicion():
    res = falsa_posicion(E, 2, 4, TOL_FP, 100)

    assert res["convergio"] is True
    assert abs(E(res["raiz"])) < 1e-6


def test_punto_fijo():
    res = punto_fijo(g, 1.0, TOL_PF, 200)

    assert res["convergio"] is True
    assert abs(g(res["raiz"]) - res["raiz"]) < 1e-6


def test_newton():
    res = newton(T_threads, dT_threads, 3.0, TOL_NEWTON, 100)

    assert res["convergio"] is True
    assert abs(T_threads(res["raiz"])) < 1e-6


def test_secante():
    res = secante(P, 0.5, 1.0, TOL_SECANTE, 100)

    assert res["convergio"] is True
    assert abs(P(res["raiz"])) < 1e-6