"""
Practica 3A - Torres de Hanoi con BACKTRACKING + interfaz grafica (Tkinter)

Estado: pila[0], pila[1], pila[2] = listas de discos (el ultimo es el de arriba).
Backtracking: se prueban los movimientos legales entre torres; si se supera el
limite de movimientos (2^n - 1) o se repite un estado de la ruta actual, se
retrocede (poda). Tambien se incluye la solucion recursiva clasica para comparar.

Ejecutar: python practica3_hanoi.py            -> interfaz grafica
          python practica3_hanoi.py --consola  -> resultados por consola
"""
import sys
import time


# ---------------------------------------------------------------------
# 1. ALGORITMO
# ---------------------------------------------------------------------
def hanoi_recursivo(n, origen, destino, auxiliar, movs):
    """Solucion recursiva clasica: T(n) = 2T(n-1) + 1 -> 2^n - 1 movimientos."""
    if n == 0:
        return
    hanoi_recursivo(n - 1, origen, auxiliar, destino, movs)
    movs.append((origen, destino))
    hanoi_recursivo(n - 1, auxiliar, destino, origen, movs)


class HanoiBacktracking:
    """Busca la secuencia de movimientos por backtracking con poda."""

    def __init__(self, n):
        self.n = n
        self.limite = 2 ** n - 1          # cota: el optimo nunca la supera
        self.pilas = [list(range(n, 0, -1)), [], []]
        self.camino = []                  # movimientos de la ruta actual
        self.visitados = set()            # estados de la ruta actual
        self.nodos = 0                    # movimientos probados
        self.retrocesos = 0               # veces que se deshace un movimiento
        self.solucion = None

    def _estado(self):
        return tuple(tuple(p) for p in self.pilas)

    def _meta(self):
        return len(self.pilas[2]) == self.n

    def resolver(self):
        t0 = time.perf_counter()
        self.visitados.add(self._estado())
        self._buscar()
        self.tiempo = time.perf_counter() - t0
        return self.solucion

    def _buscar(self):
        if self._meta():
            self.solucion = list(self.camino)
            return True
        if len(self.camino) >= self.limite:        # poda por profundidad
            return False
        for a in range(3):
            for b in range(3):
                if a == b or not self.pilas[a]:
                    continue
                disco = self.pilas[a][-1]
                if self.pilas[b] and self.pilas[b][-1] < disco:
                    continue                        # movimiento ilegal
                if self.camino and self.camino[-1][2] == disco:
                    continue                        # no mover dos veces el mismo disco
                # --- elegir ---
                self.pilas[a].pop()
                self.pilas[b].append(disco)
                est = self._estado()
                if est in self.visitados:           # poda: estado ya visto en la ruta
                    self.pilas[b].pop()
                    self.pilas[a].append(disco)
                    continue
                self.nodos += 1
                self.visitados.add(est)
                self.camino.append((a, b, disco))
                # --- explorar ---
                if self._buscar():
                    return True
                # --- deshacer (retroceso) ---
                self.camino.pop()
                self.visitados.discard(est)
                self.pilas[b].pop()
                self.pilas[a].append(disco)
                self.retrocesos += 1
        return False


def aplicar(pilas, mov):
    a, b = mov[0], mov[1]
    pilas[b].append(pilas[a].pop())


# ---------------------------------------------------------------------
# 2. CONSOLA
# ---------------------------------------------------------------------
def modo_consola():
    print("TORRES DE HANOI - Backtracking vs recursion clasica")
    print(f"{'n':>2} | {'minimo 2^n-1':>12} | {'movs. backtracking':>18} | "
          f"{'nodos':>8} | {'retrocesos':>10} | {'tiempo (ms)':>11}")
    for n in range(1, 6):
        h = HanoiBacktracking(n)
        sol = h.resolver()
        print(f"{n:>2} | {2**n-1:>12} | {len(sol):>18} | {h.nodos:>8} | "
              f"{h.retrocesos:>10} | {h.tiempo*1000:>11.2f}")
    print("\nSecuencia para n = 3 (torres 1=A, 2=B, 3=C):")
    h = HanoiBacktracking(3)
    for i, (a, b, d) in enumerate(h.resolver(), 1):
        print(f"  {i}. disco {d}: {'ABC'[a]} -> {'ABC'[b]}")


# ---------------------------------------------------------------------
# 3. INTERFAZ GRAFICA
# ---------------------------------------------------------------------
def modo_grafico():
    import tkinter as tk
    from tkinter import ttk, messagebox

    ANCHO, ALTO = 720, 330
    COLORES = ["#e6194b", "#f58231", "#ffe119", "#3cb44b", "#4363d8", "#911eb4"]

    raiz = tk.Tk()
    raiz.title("Torres de Hanoi - Backtracking")
    estado = {"pilas": [[], [], []], "movs": [], "i": 0, "job": None}

    # --- controles ---
    barra = ttk.Frame(raiz, padding=8)
    barra.pack(fill="x")
    ttk.Label(barra, text="Discos (1-5):").pack(side="left")
    var_n = tk.IntVar(value=3)
    ttk.Spinbox(barra, from_=1, to=5, textvariable=var_n, width=4).pack(side="left", padx=4)
    var_modo = tk.StringVar(value="Backtracking")
    ttk.Combobox(barra, textvariable=var_modo, state="readonly", width=14,
                 values=["Backtracking", "Recursivo"]).pack(side="left", padx=4)
    lienzo = tk.Canvas(raiz, width=ANCHO, height=ALTO, bg="white")
    lienzo.pack(padx=8, pady=4)
    info = ttk.Label(raiz, text="Presione Resolver", font=("Consolas", 10))
    info.pack(pady=4)

    def dibujar():
        lienzo.delete("all")
        n = var_n.get()
        base_y = ALTO - 30
        alto_disco = 24
        for t in range(3):
            x = ANCHO * (2 * t + 1) // 6
            lienzo.create_rectangle(x - 4, base_y - 30 - n * alto_disco, x + 4, base_y, fill="#555")
            lienzo.create_rectangle(x - 100, base_y, x + 100, base_y + 8, fill="#333")
            lienzo.create_text(x, base_y + 20, text="ABC"[t], font=("Arial", 12, "bold"))
            for k, d in enumerate(estado["pilas"][t]):
                w = 20 + d * 22
                y = base_y - (k + 1) * alto_disco
                lienzo.create_rectangle(x - w // 2, y, x + w // 2, y + alto_disco - 2,
                                        fill=COLORES[(d - 1) % len(COLORES)], outline="black")
                lienzo.create_text(x, y + alto_disco // 2 - 1, text=str(d))

    def reiniciar():
        if estado["job"]:
            raiz.after_cancel(estado["job"])
            estado["job"] = None
        n = var_n.get()
        estado["pilas"] = [list(range(n, 0, -1)), [], []]
        estado["movs"], estado["i"] = [], 0
        info.config(text="Presione Resolver")
        dibujar()

    def resolver():
        try:
            n = int(var_n.get())
        except Exception:
            messagebox.showerror("Error", "Ingrese un entero entre 1 y 5.")
            return
        if not 1 <= n <= 5:
            messagebox.showerror("Error", "El numero de discos debe estar entre 1 y 5.")
            return
        reiniciar()
        if var_modo.get() == "Backtracking":
            h = HanoiBacktracking(n)
            sol = h.resolver()
            estado["movs"] = sol
            txt = (f"Movimientos: {len(sol)} (minimo {2**n-1}) | nodos: {h.nodos} | "
                   f"retrocesos: {h.retrocesos} | {h.tiempo*1000:.2f} ms")
        else:
            lista = []
            hanoi_recursivo(n, 0, 2, 1, lista)
            estado["movs"] = [(a, b, 0) for a, b in lista]
            txt = f"Movimientos: {len(lista)} (minimo {2**n-1}) - solucion recursiva"
        info.config(text=txt)
        animar()

    def animar():
        if estado["i"] < len(estado["movs"]):
            aplicar(estado["pilas"], estado["movs"][estado["i"]])
            estado["i"] += 1
            dibujar()
            estado["job"] = raiz.after(450, animar)
        else:
            estado["job"] = None

    ttk.Button(barra, text="Resolver", command=resolver).pack(side="left", padx=4)
    ttk.Button(barra, text="Reiniciar", command=reiniciar).pack(side="left", padx=4)
    reiniciar()
    raiz.mainloop()


if __name__ == "__main__":
    if "--consola" in sys.argv:
        modo_consola()
    else:
        modo_grafico()
