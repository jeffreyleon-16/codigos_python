"""
Practica 4A - Problema de la Mochila 0/1 con Programacion Dinamica (tabulacion)

dp[i][w] = maximo valor usando los primeros i objetos con capacidad w
Caso base: dp[0][w] = 0 y dp[i][0] = 0
Recurrencia:
    si peso[i] > w : dp[i][w] = dp[i-1][w]                       (no cabe)
    si no          : dp[i][w] = max(dp[i-1][w],                  (no se toma)
                                    dp[i-1][w - peso[i]] + valor[i])  (se toma)
Respuesta: dp[n][W]; los objetos elegidos se reconstruyen recorriendo la tabla hacia atras.
Complejidad: tiempo O(n*W), espacio O(n*W).
"""


def mochila(nombres, pesos, valores, capacidad):
    n = len(pesos)
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacidad + 1):
            dp[i][w] = dp[i - 1][w]                                   # no tomar
            if pesos[i - 1] <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - pesos[i - 1]] + valores[i - 1])
    # reconstruccion
    elegidos, w = [], capacidad
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:        # el valor cambio: el objeto i fue tomado
            elegidos.append(nombres[i - 1])
            w -= pesos[i - 1]
    elegidos.reverse()
    return dp, elegidos


def imprimir_tabla(dp, nombres, capacidad):
    print("        " + " ".join(f"{w:>3}" for w in range(capacidad + 1)))
    for i, fila in enumerate(dp):
        et = "-" if i == 0 else nombres[i - 1]
        print(f"i={i} {et:>3} " + " ".join(f"{v:>3}" for v in fila))


def caso(titulo, nombres, pesos, valores, capacidad):
    print("=" * 70)
    print(titulo)
    print("=" * 70)
    print("Objeto | Peso | Valor")
    for nom, p, v in zip(nombres, pesos, valores):
        print(f"  {nom:<5}| {p:>4} | {v:>5}")
    print("Capacidad:", capacidad)
    dp, elegidos = mochila(nombres, pesos, valores, capacidad)
    print("\nTabla DP (filas = objetos, columnas = capacidad):")
    imprimir_tabla(dp, nombres, capacidad)
    mapa = {n: (p, v) for n, p, v in zip(nombres, pesos, valores)}
    print("\nVALOR MAXIMO:", dp[-1][-1])
    print("Objetos elegidos:", ", ".join(elegidos),
          "| peso total:", sum(mapa[e][0] for e in elegidos),
          "| valor total:", sum(mapa[e][1] for e in elegidos))
    print()


if __name__ == "__main__":
    caso("CASO 1 - Clasico (W = 8)", ["A", "B", "C", "D"], [2, 3, 4, 5], [3, 4, 5, 6], 8)
    caso("CASO 2 - Equipos de laboratorio (W = 10)",
         ["Laptop", "Router", "Switch", "Cable", "Disco"], [4, 3, 2, 1, 5],
         [1500, 700, 600, 100, 900], 10)
    # Contraejemplo del enfoque voraz por razon valor/peso
    caso("CASO 3 - Donde el voraz falla (W = 50)", ["X", "Y", "Z"],
         [10, 20, 30], [60, 100, 120], 50)
