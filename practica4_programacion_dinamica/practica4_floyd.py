"""
Practica 4B - Algoritmo de Floyd-Warshall (caminos minimos entre todos los pares)
con Programacion Dinamica.

D_k[i][j] = costo minimo de i a j usando solo los nodos 0..k-1 como intermedios.
Caso base: D_0 = matriz de adyacencia (0 en la diagonal, INF si no hay arista).
Recurrencia: D_k[i][j] = min( D_{k-1}[i][j], D_{k-1}[i][k] + D_{k-1}[k][j] )
Estructura auxiliar: sig[i][j] = siguiente nodo en el camino minimo de i a j.
Complejidad: tiempo O(n^3), espacio O(n^2). Admite pesos negativos (sin ciclos negativos).
"""
INF = float("inf")


def floyd(matriz):
    n = len(matriz)
    d = [fila[:] for fila in matriz]
    sig = [[j if matriz[i][j] != INF and i != j else None for j in range(n)] for i in range(n)]
    historia = [[fila[:] for fila in d]]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
                    sig[i][j] = sig[i][k]
        historia.append([fila[:] for fila in d])
    ciclo_negativo = any(d[i][i] < 0 for i in range(n))
    return d, sig, historia, ciclo_negativo


def camino(sig, i, j):
    if sig[i][j] is None and i != j:
        return None
    ruta = [i]
    while i != j:
        i = sig[i][j]
        ruta.append(i)
    return ruta


def imprimir(m, nombres, titulo):
    print(titulo)
    print("      " + " ".join(f"{n:>4}" for n in nombres))
    for n, fila in zip(nombres, m):
        print(f"{n:>4}  " + " ".join(f"{('INF' if v == INF else int(v)):>4}" for v in fila))
    print()


if __name__ == "__main__":
    nombres = ["A", "B", "C", "D", "E"]
    # Red de 5 nodos (grafo dirigido). Aristas: A->B 3, A->C 8, A->E -4, B->D 1, B->E 7,
    # C->B 4, D->A 2, D->C -5, E->D 6
    M = [[0, 3, 8, INF, -4],
         [INF, 0, INF, 1, 7],
         [INF, 4, 0, INF, INF],
         [2, INF, -5, 0, INF],
         [INF, INF, INF, 6, 0]]
    imprimir(M, nombres, "D0 (matriz de adyacencia inicial):")
    d, sig, historia, neg = floyd(M)
    for k in range(1, len(nombres) + 1):
        imprimir(historia[k], nombres, f"D{k} (intermedios permitidos: {', '.join(nombres[:k])}):")
    print("Ciclo negativo:", "SI" if neg else "NO")
    print("\nCaminos minimos (origen -> destino):")
    for i in range(len(nombres)):
        for j in range(len(nombres)):
            if i != j:
                r = camino(sig, i, j)
                txt = " -> ".join(nombres[x] for x in r) if r else "sin camino"
                print(f"  {nombres[i]} -> {nombres[j]}: costo {int(d[i][j]):>3} | {txt}")
    # Caso 2: red de ciudades (grafo no dirigido)
    print("\n" + "=" * 60 + "\nCASO 2 - Red de ciudades (no dirigido, km)\n" + "=" * 60)
    ciudades = ["Lima", "Ica", "Huancayo", "Ayacucho"]
    N2 = [[0, 300, 300, INF],
          [300, 0, INF, 330],
          [300, INF, 0, 250],
          [INF, 330, 250, 0]]
    imprimir(N2, ciudades, "D0:")
    d2, sig2, _, _ = floyd(N2)
    imprimir(d2, ciudades, "Matriz final de distancias minimas:")
    r = camino(sig2, 0, 3)
    print("Lima -> Ayacucho:", " -> ".join(ciudades[x] for x in r), "| costo", int(d2[0][3]), "km")
