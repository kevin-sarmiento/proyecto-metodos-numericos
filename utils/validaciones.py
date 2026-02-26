"""
Módulo de validaciones para métodos numéricos.

Contiene verificaciones previas y durante la ejecución
para evitar errores matemáticos, entradas inválidas
y divergencias numéricas.
"""

from typing import Callable
import math


# ============================================================
# VALIDACIÓN DE NÚMEROS
# ============================================================

def validar_numero_real(valor: float, nombre: str) -> None:
    """
    Verifica que un valor sea un número real válido.

    Raises
    ------
    ValueError
        Si el valor es NaN o infinito.
    """
    if math.isnan(valor) or math.isinf(valor):
        raise ValueError(f"El valor '{nombre}' no es un número real válido")


# ============================================================
# VALIDACIÓN DE INTERVALOS
# ============================================================

def validar_intervalo(funcion: Callable[[float], float], a: float, b: float) -> None:
    """
    Verifica que el intervalo sea válido y contenga cambio de signo.
    """

    validar_numero_real(a, "a")
    validar_numero_real(b, "b")

    if a >= b:
        raise ValueError("El extremo izquierdo debe ser menor que el derecho")

    try:
        fa = funcion(a)
        fb = funcion(b)
    except Exception as exc:
        raise ValueError(f"La función no puede evaluarse en el intervalo: {exc}")

    validar_numero_real(fa, "f(a)")
    validar_numero_real(fb, "f(b)")

    if fa * fb > 0:
        raise ValueError("El intervalo no encierra raíz (no existe cambio de signo)")


# ============================================================
# VALIDACIÓN DE PARÁMETROS GENERALES
# ============================================================

def validar_tolerancia(tolerancia: float) -> None:
    """Verifica que la tolerancia sea válida."""

    validar_numero_real(tolerancia, "tolerancia")

    if tolerancia <= 0:
        raise ValueError("La tolerancia debe ser positiva")

    if tolerancia > 1:
        raise ValueError("La tolerancia debe ser menor o igual a 1")


def validar_iteraciones(max_iteraciones: int) -> None:
    """Verifica que el número máximo de iteraciones sea válido."""

    if max_iteraciones <= 0:
        raise ValueError("El número máximo de iteraciones debe ser positivo")


# ============================================================
# VALIDACIONES DURANTE ITERACIONES
# ============================================================

def validar_derivada(derivada: Callable[[float], float], x: float) -> None:
    """
    Evita división por cero en Newton.
    """

    try:
        valor = derivada(x)
    except Exception as exc:
        raise ValueError(f"No se puede evaluar la derivada: {exc}")

    if abs(valor) < 1e-14:
        raise ZeroDivisionError("La derivada es aproximadamente cero")


def detectar_divergencia(x: float, limite: float = 1e6) -> None:
    """
    Detecta divergencia numérica.
    """

    validar_numero_real(x, "x")

    if abs(x) > limite:
        raise RuntimeError("El método está divergiendo (valor excede límite permitido)")