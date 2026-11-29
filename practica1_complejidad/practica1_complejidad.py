# ==========================================================
# PRACTICA 1: COMPLEJIDAD ALGORITMICA, BUCLES Y CONDICIONALES
# Curso: Analisis de Algoritmos y Estrategias de Programacion
# Contiene los 10 casos de la practica (cada uno cuenta la
# operacion dominante "ops" para comprobar el crecimiento).
# ==========================================================

# ==========================================================
# CASO 1: Secuencial: Suma de Gauss
# ==========================================================
print("\n--- CASO 1: Secuencial: Suma de Gauss ---")
def suma_gauss(n):
    ops = 0
    r = n * (n + 1) // 2; ops += 3   # una suma, un producto, una división
    return r, ops

print(suma_gauss(100))

# ==========================================================
# CASO 2: Condicional: Clasificar una nota
# ==========================================================
print("\n--- CASO 2: Condicional: Clasificar una nota ---")
def clasificar(nota):
    ops = 1                      # primera comparación
    if nota >= 18: r = "Excelente"
    else:
        ops += 1
        if nota >= 14: r = "Bueno"
        else:
            ops += 1
            r = "Regular" if nota >= 11 else "Desaprobado"
    return r, ops

print([clasificar(x) for x in (19, 15, 12, 5)])

# ==========================================================
# CASO 3: Bucle simple: Búsqueda lineal
# ==========================================================
print("\n--- CASO 3: Bucle simple: Búsqueda lineal ---")
def busqueda_lineal(a, x):
    ops = 0
    for i in range(len(a)):
        ops += 1                    # comparación a[i] == x
        if a[i] == x: return i, ops
    return -1, ops

for n in (10, 100, 1000):
    a = list(range(n))
    print(n, busqueda_lineal(a, 0)[1], busqueda_lineal(a, n // 2)[1], busqueda_lineal(a, -1)[1])

# ==========================================================
# CASO 4: Bucle dependiente de una variable: Contar duplicaciones (i *= 2)
# ==========================================================
print("\n--- CASO 4: Bucle dependiente de una variable: Contar duplicaciones (i *= 2) ---")
def contar_dobles(n):
    i, ops = 1, 0
    while i < n:
        ops += 1
        i *= 2
    return ops

for n in (16, 1024, 10**6, 10**9):
    print(n, contar_dobles(n))

# ==========================================================
# CASO 5: Bucle dependiente de la raíz (d² ≤ n): Primalidad por fuerza bruta
# ==========================================================
print("\n--- CASO 5: Bucle dependiente de la raíz (d² ≤ n): Primalidad por fuerza bruta ---")
def es_primo(n):
    if n < 2: return False, 1
    ops, d = 0, 2
    while d * d <= n:
        ops += 1                    # prueba de divisibilidad
        if n % d == 0: return False, ops
        d += 1
    return True, ops

for n in (97, 9973, 1000003, 999999937):
    print(n, es_primo(n))
print(1000000, es_primo(1000000))

# ==========================================================
# CASO 6: Bucles anidados dependientes (j > i): Par con suma objetivo
# ==========================================================
print("\n--- CASO 6: Bucles anidados dependientes (j > i): Par con suma objetivo ---")
def par_suma(a, t):
    ops = 0
    for i in range(len(a)):
        for j in range(i + 1, len(a)):   # j depende de i
            ops += 1
            if a[i] + a[j] == t: return (i, j), ops
    return None, ops

for n in (10, 100, 1000):
    a = list(range(n))
    print(n, par_suma(a, 1)[1], par_suma(a, -5)[1])

# ==========================================================
# CASO 7: Bucle con bucle logarítmico: Doble recorrido n · log n
# ==========================================================
print("\n--- CASO 7: Bucle con bucle logarítmico: Doble recorrido n · log n ---")
def n_log_n(n):
    ops = 0
    for i in range(n):
        j = 1
        while j < n:
            ops += 1
            j *= 2
    return ops

for n in (8, 64, 512, 1024):
    print(n, n_log_n(n))

# ==========================================================
# CASO 8: Triple anidado: Multiplicación de matrices
# ==========================================================
print("\n--- CASO 8: Triple anidado: Multiplicación de matrices ---")
def mult_matrices(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    ops = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
                ops += 1
    return C, ops

for n in (2, 10, 50, 100):
    A = [[1] * n for _ in range(n)]
    print(n, mult_matrices(A, A)[1])

# ==========================================================
# CASO 9: Recursión múltiple: Fibonacci recursivo
# ==========================================================
print("\n--- CASO 9: Recursión múltiple: Fibonacci recursivo ---")
llamadas = 0
def fib(n):
    global llamadas
    llamadas += 1
    if n <= 1: return n
    return fib(n - 1) + fib(n - 2)

for n in (5, 10, 20, 25, 30):
    llamadas = 0
    r = fib(n)
    print(n, r, llamadas)

# ==========================================================
# CASO 10: Recursión con bucle: Generar todas las permutaciones
# ==========================================================
print("\n--- CASO 10: Recursión con bucle: Generar todas las permutaciones ---")
def permutar(elems, parcial, res):
    if not elems:                      # caso base: se armó una permutación
        res.append(parcial[:])
        return
    for i in range(len(elems)):        # elegir cada elemento restante
        parcial.append(elems[i])
        permutar(elems[:i] + elems[i+1:], parcial, res)
        parcial.pop()

for n in (3, 4, 6, 8):
    res = []
    permutar(list(range(n)), [], res)
    print(n, len(res))

r = []
permutar(['A', 'B', 'C'], [], r)
print(r)
