"""
Definición de funciones matemáticas para los ejercicios
de métodos numéricos aplicados a Ingeniería de Software.

Incluye:
- Funciones originales
- Derivadas analíticas (cuando aplican)
- Funciones transformadas para punto fijo
- Diccionarios de integración con la interfaz gráfica
"""

import math
from typing import Callable, Dict


# =====================================================
# EJERCICIO 1 — OPTIMIZACIÓN HASH TABLE
# =====================================================

def T_lambda(lam: float) -> float:
    """
    Función de tiempo promedio de búsqueda en una hash table.

    Parameters
    ----------
    lam : float
        Factor de carga λ.

    Returns
    -------
    float
        Valor de T(λ).
    """
    return 2.5 + 0.8 * lam**2 - 3.2 * lam + math.log(lam + 1)


def dT_lambda(lam: float) -> float:
    """
    Derivada de T(λ). Su raíz corresponde al mínimo.

    Returns
    -------
    float
        Valor de T'(λ).
    """
    return 1.6 * lam - 3.2 + 1 / (lam + 1)


# =====================================================
# EJERCICIO 2 — BALANCEO DE CARGA
# =====================================================

def E(x: float) -> float:
    """
    Función de eficiencia del sistema distribuido.

    Returns
    -------
    float
        Valor de E(x).
    """
    return x**3 - 6 * x**2 + 11 * x - 6.5


# =====================================================
# EJERCICIO 3 — PUNTO FIJO
# =====================================================

def g(x: float) -> float:
    """
    Función en forma de punto fijo: x = g(x).

    Returns
    -------
    float
        Valor de g(x).
    """
    return 0.5 * math.cos(x) + 1.5


def f_punto_fijo(x: float) -> float:
    """
    Función equivalente f(x) = g(x) - x.

    Se usa para mostrar convergencia en la interfaz.
    """
    return g(x) - x


def dg(x: float) -> float:
    """
    Derivada de g(x) para análisis de convergencia.

    Condición: |g'(x)| < 1
    """
    return -0.5 * math.sin(x)


# =====================================================
# EJERCICIO 4 — CONCURRENCIA (THREADS)
# =====================================================

def T_threads(n: float) -> float:
    """
    Modelo de tiempo de ejecución en sistema paralelo.

    Returns
    -------
    float
        Valor de T(n).
    """
    return n**3 - 8 * n**2 + 20 * n - 16


def dT_threads(n: float) -> float:
    """
    Derivada analítica de T(n).

    Returns
    -------
    float
        Valor de T'(n).
    """
    return 3 * n**2 - 16 * n + 20


# =====================================================
# EJERCICIO 5 — FINANZAS
# =====================================================

def P(x: float) -> float:
    """
    Modelo financiero de punto de equilibrio.

    Returns
    -------
    float
        Valor de P(x).
    """
    return x * math.exp(-x / 2) - 0.3


def dP(x: float) -> float:
    """
    Derivada analítica de P(x).

    Returns
    -------
    float
        Valor de P'(x).
    """
    return math.exp(-x / 2) * (1 - x / 2)


# =====================================================
# DICCIONARIOS PARA INTEGRACIÓN CON LA INTERFAZ
# =====================================================

# Funciones principales para métodos cerrados y abiertos
FUNCIONES_DISPONIBLES: Dict[str, Callable[[float], float]] = {
    "Hash Table T'(λ)": dT_lambda,  # Se usa la derivada para optimización
    "Balanceo E(x)": E,
    "Punto Fijo g(x)-x": f_punto_fijo,
    "Threads T(n)": T_threads,
    "Finanzas P(x)": P,
}

# Derivadas disponibles para Newton-Raphson
DERIVADAS: Dict[str, Callable[[float], float] | None] = {
    "Hash Table T'(λ)": None,  # Ya se usa derivada
    "Balanceo E(x)": None,
    "Threads T(n)": dT_threads,
    "Finanzas P(x)": dP,
}

# Funciones g(x) específicas para punto fijo
FUNCIONES_G: Dict[str, Callable[[float], float]] = {
    "Punto Fijo g(x)-x": g
}