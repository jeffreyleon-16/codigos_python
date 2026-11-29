"""
Practica 3B - Salto del Caballo (Knight's Tour) con BACKTRACKING + GUI (Tkinter)

El caballo debe visitar las N x N casillas una sola vez. Se prueban los 8
movimientos en L; si se llega a un callejon sin salida se retrocede (backtracking).
Orden de prueba de movimientos:
  - "Fijo": el orden de la lista MOVS (backtracking puro, muy lento en N >= 7).
  - "Warnsdorff": primero la casilla con menos salidas (heuristica de orden que
    sigue siendo backtracking, pero reduce drasticamente los retrocesos).

Ejecutar: python practica3_caballo.py            -> interfaz grafica
          python practica3_caballo.py --consola  -> resultados por consola
"""
import sys
import time

MOVS = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]


class Caballo:
    def __init__(self, n, fila, col, warnsdorff=True, max_nodos=5_000_000):
        self.n = n
        self.tablero = [[0] * n for _ in range(n)]   # 0 = libre; k = k-esimo salto
        self.fila0, self.col0 = fila, col
        self.warns = warnsdorff
        self.max_nodos = max_nodos
        self.nodos = 0          # casillas visitadas (asignaciones)
        self.retrocesos = 0
        self.resuelto = False
        self.abortado = False

    def _libre(self, f, c):
        return 0 <= f < self.n and 0 <= c < self.n and self.tablero[f][c] == 0

    def _salidas(self, f, c):
        return sum(self._libre(f + df, c + dc) for df, dc in MOVS)

    def _candidatos(self, f, c):
        cand = [(f + df, c + dc) for df, dc in MOVS if self._libre(f + df, c + dc)]
        if self.warns:
            cand.sort(key=lambda p: self._salidas(*p))
        return cand

    def resolver(self):
        t0 = time.perf_counter()
        self.tablero[self.fila0][self.col0] = 1
        self.nodos = 1
        self.resuelto = self._saltar(self.fila0, self.col0, 2)
        self.tiempo = time.perf_counter() - t0
        return self.resuelto

    def _saltar(self, f, c, paso):
        if paso > self.n * self.n:
            return True                              # todas las casillas visitadas
        if self.nodos >= self.max_nodos:
            self.abortado = True
            return False
        for nf, nc in self._candidatos(f, c):
            self.tablero[nf][nc] = paso              # elegir
            self.nodos += 1
            if self._saltar(nf, nc, paso + 1):       # explorar
                return True
            if self.abortado:
                return False
            self.tablero[nf][nc] = 0                 # deshacer
            self.retrocesos += 1
        return False

    def recorrido(self):
        pos = {}
        for f in range(self.n):
            for c in range(self.n):
                pos[self.tablero[f][c]] = (f, c)
        return [pos[k] for k in sorted(pos) if k > 0]


def imprimir(tab):
    n = len(tab)
    for fila in tab:
        print(" ".join(f"{v:>2}" for v in fila))


def modo_consola():
    print("SALTO DEL CABALLO - Backtracking")
    print(f"{'N':>2} | {'inicio':>6} | {'orden':>10} | {'resuelto':>8} | {'nodos':>9} | "
          f"{'retroc.':>8} | {'tiempo (ms)':>11}")
    pruebas = [(5, 0, 0, False), (5, 0, 0, True), (6, 0, 0, True),
               (8, 0, 0, True), (8, 3, 3, True), (6, 0, 0, False)]
    for n, f, c, w in pruebas:
        k = Caballo(n, f, c, w, max_nodos=3_000_000)
        ok = k.resolver()
        est = "SI" if ok else ("abortado" if k.abortado else "NO")
        print(f"{n:>2} | ({f},{c}) | {'Warnsdorff' if w else 'Fijo':>10} | {est:>8} | "
              f"{k.nodos:>9} | {k.retrocesos:>8} | {k.tiempo*1000:>11.2f}")
    print("\nTablero 5x5 desde (0,0) (numero = orden del salto):")
    k = Caballo(5, 0, 0, False)
    k.resolver()
    imprimir(k.tablero)
    print("\nTablero 8x8 desde (0,0) con Warnsdorff:")
    k = Caballo(8, 0, 0, True)
    k.resolver()
    imprimir(k.tablero)


def modo_grafico():
    import tkinter as tk
    from tkinter import ttk, messagebox

    TAM = 60
    raiz = tk.Tk()
    raiz.title("Salto del Caballo - Backtracking")
    est = {"k": None, "ruta": [], "i": 0, "job": None}

    barra = ttk.Frame(raiz, padding=8)
    barra.pack(fill="x")
    ttk.Label(barra, text="N (5-8):").pack(side="left")
    var_n = tk.IntVar(value=6)
    ttk.Spinbox(barra, from_=5, to=8, textvariable=var_n, width=4).pack(side="left", padx=4)
    var_w = tk.BooleanVar(value=True)
    ttk.Checkbutton(barra, text="Orden Warnsdorff", variable=var_w).pack(side="left", padx=6)
    lienzo = tk.Canvas(raiz, width=8 * TAM, height=8 * TAM, bg="white")
    lienzo.pack(padx=8, pady=4)
    info = ttk.Label(raiz, text="Haga clic en una casilla para fijar el inicio y pulse Resolver",
                     font=("Consolas", 10))
    info.pack(pady=4)
    inicio = {"f": 0, "c": 0}

    def dibujar(hasta=None):
        lienzo.delete("all")
        n = var_n.get()
        lienzo.config(width=n * TAM, height=n * TAM)
        for f in range(n):
            for c in range(n):
                color = "#f0d9b5" if (f + c) % 2 == 0 else "#b58863"
                lienzo.create_rectangle(c * TAM, f * TAM, (c + 1) * TAM, (f + 1) * TAM,
                                        fill=color, outline="")
        ruta = est["ruta"][: (hasta if hasta is not None else 0)]
        for a, b in zip(ruta, ruta[1:]):
            lienzo.create_line(a[1] * TAM + TAM // 2, a[0] * TAM + TAM // 2,
                               b[1] * TAM + TAM // 2, b[0] * TAM + TAM // 2,
                               fill="#1f4e9c", width=2)
        for k, (f, c) in enumerate(ruta, 1):
            lienzo.create_text(c * TAM + TAM // 2, f * TAM + TAM // 2, text=str(k),
                               font=("Arial", 14, "bold"), fill="#7b1e1e")
        if not ruta:
            lienzo.create_oval(inicio["c"] * TAM + 15, inicio["f"] * TAM + 15,
                               inicio["c"] * TAM + TAM - 15, inicio["f"] * TAM + TAM - 15,
                               fill="#3cb44b")

    def clic(ev):
        if est["job"]:
            return
        n = var_n.get()
        f, c = ev.y // TAM, ev.x // TAM
        if 0 <= f < n and 0 <= c < n:
            inicio["f"], inicio["c"] = f, c
            est["ruta"] = []
            dibujar()

    def resolver():
        try:
            n = int(var_n.get())
        except Exception:
            messagebox.showerror("Error", "N debe ser un entero entre 5 y 8.")
            return
        if not 5 <= n <= 8:
            messagebox.showerror("Error", "N debe estar entre 5 y 8.")
            return
        if inicio["f"] >= n or inicio["c"] >= n:
            inicio["f"] = inicio["c"] = 0
        k = Caballo(n, inicio["f"], inicio["c"], var_w.get(), max_nodos=2_000_000)
        ok = k.resolver()
        if not ok:
            msg = "Se alcanzo el limite de nodos" if k.abortado else "No existe recorrido"
            info.config(text=f"{msg} (nodos: {k.nodos}, retrocesos: {k.retrocesos}). "
                             "Pruebe con Warnsdorff.")
            est["ruta"] = []
            dibujar()
            return
        est["ruta"], est["i"] = k.recorrido(), 0
        info.config(text=f"Recorrido completo | nodos: {k.nodos} | retrocesos: {k.retrocesos} "
                         f"| {k.tiempo*1000:.2f} ms")
        animar()

    def animar():
        est["i"] += 1
        dibujar(est["i"])
        if est["i"] < len(est["ruta"]):
            est["job"] = raiz.after(120, animar)
        else:
            est["job"] = None

    ttk.Button(barra, text="Resolver", command=resolver).pack(side="left", padx=4)
    lienzo.bind("<Button-1>", clic)
    dibujar()
    raiz.mainloop()


if __name__ == "__main__":
    if "--consola" in sys.argv:
        modo_consola()
    else:
        modo_grafico()
