import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import time

from metodos.biseccion import biseccion
from metodos.falsa_posicion import falsa_posicion
from metodos.punto_fijo import punto_fijo
from metodos.newton import newton
from metodos.secante import secante

from funciones.definiciones import FUNCIONES_DISPONIBLES, DERIVADAS, FUNCIONES_G
from utils.validaciones import validar_tolerancia, validar_iteraciones


class App:
    """Interfaz gráfica principal para visualizar métodos numéricos."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Métodos Numéricos")
        self.root.geometry("1200x720")

        self.crear_panel_entrada()
        self.crear_tabla()
        self.crear_graficas()
        self.crear_panel_resultados()

    # ================= PANEL ENTRADA =================
    def crear_panel_entrada(self) -> None:
        frame = ttk.LabelFrame(self.root, text="Parámetros")
        frame.pack(fill="x", padx=5, pady=5)

        ttk.Label(frame, text="Método").grid(row=0, column=0)
        self.metodo = ttk.Combobox(frame, values=[
            "Biseccion", "Falsa Posicion", "Punto Fijo", "Newton", "Secante"
        ], width=15)
        self.metodo.current(0)
        self.metodo.grid(row=0, column=1)
        self.metodo.bind("<<ComboboxSelected>>", self.actualizar_campos)

        ttk.Label(frame, text="Función").grid(row=0, column=2)
        self.funcion = ttk.Combobox(frame, values=list(FUNCIONES_DISPONIBLES.keys()), width=25)
        self.funcion.current(0)
        self.funcion.grid(row=0, column=3)

        labels = ["a", "b", "x0", "x1", "Tolerancia", "Iteraciones"]
        self.entries: dict[str, ttk.Entry] = {}

        for i, txt in enumerate(labels):
            ttk.Label(frame, text=txt).grid(row=1, column=i * 2)
            e = ttk.Entry(frame, width=10)
            e.grid(row=1, column=i * 2 + 1)
            self.entries[txt] = e

        self.entries["Tolerancia"].insert(0, "1e-6")
        self.entries["Iteraciones"].insert(0, "100")

        ttk.Button(frame, text="Calcular", command=self.calcular).grid(row=2, column=0, pady=5)
        ttk.Button(frame, text="Limpiar", command=self.limpiar).grid(row=2, column=1)

        self.actualizar_campos()

    def actualizar_campos(self, *_: object) -> None:
        """Activa/desactiva campos según el método seleccionado."""
        metodo = self.metodo.get()

        estado = {
            "a": metodo in ["Biseccion", "Falsa Posicion"],
            "b": metodo in ["Biseccion", "Falsa Posicion"],
            "x0": metodo in ["Punto Fijo", "Newton", "Secante"],
            "x1": metodo == "Secante",
        }

        for key in ["a", "b", "x0", "x1"]:
            self.entries[key].config(state="normal" if estado[key] else "disabled")

    # ================= TABLA =================
    def crear_tabla(self) -> None:
        frame = ttk.Frame(self.root)
        frame.pack(fill="both", expand=True)

        columnas = ("n", "xn", "f(xn)", "error_abs", "error_rel")
        self.tree = ttk.Treeview(frame, columns=columnas, show="headings", height=12)

        for c in columnas:
            self.tree.heading(c, text=c)
            self.tree.column(c, anchor="center", width=120)

        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    # ================= GRAFICAS =================
    def crear_graficas(self) -> None:
        frame = ttk.Frame(self.root)
        frame.pack(fill="both", expand=True)

        self.fig = Figure(figsize=(7, 3.5), dpi=100)
        self.ax1 = self.fig.add_subplot(121)
        self.ax2 = self.fig.add_subplot(122)

        self.canvas = FigureCanvasTkAgg(self.fig, master=frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    # ================= RESULTADOS =================
    def crear_panel_resultados(self) -> None:
        frame = ttk.LabelFrame(self.root, text="Resultados Finales")
        frame.pack(fill="x")

        self.lbl_raiz = ttk.Label(frame, text="Raíz:")
        self.lbl_iter = ttk.Label(frame, text="Iteraciones:")
        self.lbl_error = ttk.Label(frame, text="Error:")
        self.lbl_tiempo = ttk.Label(frame, text="Tiempo:")
        self.lbl_estado = ttk.Label(frame, text="Estado:")

        for i, lbl in enumerate([self.lbl_raiz, self.lbl_iter, self.lbl_error, self.lbl_tiempo, self.lbl_estado]):
            lbl.grid(row=0, column=i, padx=15)

    # ================= CALCULAR =================
    def calcular(self) -> None:
        try:
            metodo = self.metodo.get()
            nombre_funcion = self.funcion.get()

            f = FUNCIONES_DISPONIBLES[nombre_funcion]

            tol = float(self.entries["Tolerancia"].get())
            max_iter = int(self.entries["Iteraciones"].get())

            validar_tolerancia(tol)
            validar_iteraciones(max_iter)

            start = time.time()

            if metodo == "Biseccion":
                a = float(self.entries["a"].get())
                b = float(self.entries["b"].get())
                res = biseccion(f, a, b, tol, max_iter)

            elif metodo == "Falsa Posicion":
                a = float(self.entries["a"].get())
                b = float(self.entries["b"].get())
                res = falsa_posicion(f, a, b, tol, max_iter)

            elif metodo == "Punto Fijo":
                x0 = float(self.entries["x0"].get())
                g = FUNCIONES_G[nombre_funcion]
                res = punto_fijo(g, x0, tol, max_iter)

            elif metodo == "Newton":
                x0 = float(self.entries["x0"].get())
                df = DERIVADAS[nombre_funcion]
                if df is None:
                    raise ValueError("La función no tiene derivada disponible para Newton")
                res = newton(f, df, x0, tol, max_iter)

            else:
                x0 = float(self.entries["x0"].get())
                x1 = float(self.entries["x1"].get())
                res = secante(f, x0, x1, tol, max_iter)

            tiempo = time.time() - start
            self.mostrar(res, f, metodo, tiempo)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= MOSTRAR RESULTADOS =================
    def mostrar(self, res: dict, f, metodo: str, tiempo: float) -> None:
        self.tree.delete(*self.tree.get_children())

        xs: list[float] = []
        errs: list[float] = []

        for r in res["iteraciones"]:
            self.tree.insert("", "end", values=(
                r["n"],
                f"{r['xn']:.8e}",
                f"{r['fx']:.8e}",
                f"{r['ea']:.8e}",
                f"{r['er']:.8e}"
            ))
            xs.append(r["xn"])
            errs.append(max(r["ea"], 1e-16))

        self.ax1.clear()
        X = np.linspace(min(xs) - 1, max(xs) + 1, 400)
        Y = [f(x) for x in X]

        self.ax1.plot(X, Y, label="f(x)")
        self.ax1.scatter(xs, [f(x) for x in xs], color="red", label="Iteraciones")

        # raiz final
        self.ax1.scatter(res["raiz"], f(res["raiz"]), color="green", s=120, marker="*", label="Raíz")

        # tangentes newton
        if metodo == "Newton":
            for r in res["iteraciones"]:
                if "dfx" in r:
                    x = r["xn"]
                    fx = r["fx"]
                    dfx = r["dfx"]
                    y_tan = fx + dfx * (X - x)
                    self.ax1.plot(X, y_tan, linestyle="--", alpha=0.4)

        # secantes falsa posicion/secante
        if metodo in ["Falsa Posicion", "Secante"]:
            for i in range(1, len(xs)):
                x0, x1 = xs[i-1], xs[i]
                y0, y1 = f(x0), f(x1)
                if x1 != x0:
                    m = (y1 - y0) / (x1 - x0)
                    y_sec = y0 + m * (X - x0)
                    self.ax1.plot(X, y_sec, linestyle="--", alpha=0.4)

        self.ax1.axhline(0)
        self.ax1.set_title("Visualización del método")
        self.ax1.legend()

        # error
        self.ax2.clear()
        self.ax2.semilogy(range(1, len(errs) + 1), errs)
        self.ax2.set_xlabel("Iteración")
        self.ax2.set_ylabel("Error absoluto")
        self.ax2.set_title("Convergencia")

        self.canvas.draw()

        self.lbl_raiz.config(text=f"Raíz: {res['raiz']:.10f}")
        self.lbl_iter.config(text=f"Iteraciones: {len(xs)}")
        self.lbl_error.config(text=f"Error: {errs[-1]:.3e}")
        self.lbl_tiempo.config(text=f"Tiempo: {tiempo:.4f}s")
        self.lbl_estado.config(text="Convergió" if res["convergio"] else "No convergió")

    # ================= LIMPIAR =================
    def limpiar(self) -> None:
        self.tree.delete(*self.tree.get_children())
        self.ax1.clear()
        self.ax2.clear()
        self.canvas.draw()


def iniciar_app() -> None:
    root = tk.Tk()
    App(root)
    root.mainloop()