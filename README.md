# 📊 Métodos Numéricos para Ecuaciones No Lineales

Aplicación desarrollada en **Python** que implementa y visualiza cinco métodos numéricos clásicos para el cálculo de raíces de ecuaciones no lineales mediante una interfaz gráfica interactiva (**Tkinter + Matplotlib**).

El software permite analizar el comportamiento numérico, estabilidad y velocidad de convergencia de distintos algoritmos iterativos aplicados a problemas reales de Ingeniería de Software.

---

## 🎯 Objetivo

Comparar el rendimiento de métodos de búsqueda de raíces evaluando:

- Convergencia
- Precisión
- Velocidad
- Estabilidad numérica
- Sensibilidad al punto inicial

---

## 🧮 Métodos Implementados

| Método | Tipo | Característica principal |
|------|------|------|
| Bisección | Cerrado | Siempre converge si hay cambio de signo |
| Falsa Posición | Cerrado | Más rápido que bisección |
| Punto Fijo | Abierto | Depende de la función g(x) |
| Newton-Raphson | Abierto | Convergencia cuadrática |
| Secante | Abierto | No requiere derivada |

---

## 📚 Problemas Aplicados

| Ejercicio | Contexto | Variable encontrada |
|--------|------|------|
| Hash Table | Optimización de cache | Factor de carga óptimo |
| Balanceo | Sistema distribuido | Workers óptimos |
| Base de Datos | Saturación SaaS | Punto crítico |
| Threads | Paralelismo | Número óptimo de hilos |
| Finanzas | Modelo económico | Punto de equilibrio |

---

## 🖥️ Funcionalidades

La aplicación permite:

- Seleccionar método numérico
- Seleccionar función del problema
- Visualizar tabla iterativa
- Calcular error absoluto y relativo
- Graficar función y aproximaciones
- Graficar convergencia del error (escala log)
- Medir tiempo de ejecución
- Detectar divergencia automáticamente
- Validar entradas del usuario

---

## 📈 Visualización

La interfaz muestra:

### Tabla iterativa
- Iteración
- Aproximación
- f(x)
- Error absoluto
- Error relativo

### Gráfica de la función
- Curva f(x)
- Aproximaciones del método

### Gráfica de convergencia
- Error vs iteración (escala logarítmica)

---

## ⚙️ Requisitos

- Python 3.10 o superior
- pip

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

## ▶️ Ejecución

```bash
python main.py
```

---

## 🧪 Pruebas Unitarias

```bash
pip install pytest
pytest
```

---

## 📁 Estructura del Proyecto

```
proyecto_metodos_numericos/
│
├── metodos/            # Algoritmos numéricos
├── funciones/          # Definición de funciones matemáticas
├── interfaz/           # Interfaz gráfica
├── utils/              # Validaciones y manejo de errores
├── tests/              # Pruebas unitarias
│
├── main.py             # Punto de entrada
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Conclusión Académica

Los métodos cerrados (Bisección y Falsa Posición) garantizan convergencia pero son más lentos, mientras que los métodos abiertos (Newton y Secante) son más rápidos pero dependen fuertemente del punto inicial y la forma de la función.

Esto demuestra el compromiso clásico en métodos numéricos entre:

> **robustez vs velocidad**

---

## 👨‍💻 Autor

Proyecto académico — Métodos Numéricos para Ingeniería de Software