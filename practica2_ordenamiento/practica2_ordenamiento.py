"""
Practica 2 - Algoritmos de ordenamiento (implementados a mano, sin sorted()/sort())
Burbuja, Insercion, Seleccion, Quicksort y Mergesort con menu de opciones.
Todos operan sobre el MISMO conjunto de datos (cada uno recibe una copia).
Cada funcion devuelve (lista_ordenada, comparaciones) para poder compararlos.
"""
import random
import time


def burbuja(a):
    """Compara elementos adyacentes e intercambia. Corte anticipado si no hay cambios."""
    a, comp = a.copy(), 0
    n = len(a)
    for i in range(n - 1):
        hubo_cambio = False
        for j in range(n - 1 - i):
            comp += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                hubo_cambio = True
        if not hubo_cambio:
            break
    return a, comp


def insercion(a):
    """Inserta cada elemento en su lugar dentro de la parte izquierda ya ordenada."""
    a, comp = a.copy(), 0
    for i in range(1, len(a)):
        actual, j = a[i], i - 1
        while j >= 0:
            comp += 1
            if a[j] > actual:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = actual
    return a, comp


def seleccion(a):
    """Busca el menor de la parte no ordenada y lo coloca al inicio de esa parte."""
    a, comp = a.copy(), 0
    n = len(a)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            comp += 1
            if a[j] < a[menor]:
                menor = j
        if menor != i:
            a[i], a[menor] = a[menor], a[i]
    return a, comp


def quicksort(a):
    """Divide en menores / iguales / mayores respecto de un pivote central (recursivo)."""
    if len(a) <= 1:
        return a.copy(), 0
    pivote = a[len(a) // 2]
    menores = [x for x in a if x < pivote]
    iguales = [x for x in a if x == pivote]
    mayores = [x for x in a if x > pivote]
    izq, c1 = quicksort(menores)
    der, c2 = quicksort(mayores)
    return izq + iguales + der, c1 + c2 + 2 * len(a)   # 2 comparaciones por elemento


def mergesort(a):
    """Divide en mitades, ordena cada una y las mezcla (recursivo)."""
    if len(a) <= 1:
        return a.copy(), 0
    medio = len(a) // 2
    izq, c1 = mergesort(a[:medio])
    der, c2 = mergesort(a[medio:])
    res, i, j, comp = [], 0, 0, c1 + c2
    while i < len(izq) and j < len(der):
        comp += 1
        if izq[i] <= der[j]:
            res.append(izq[i]); i += 1
        else:
            res.append(der[j]); j += 1
    res.extend(izq[i:])
    res.extend(der[j:])
    return res, comp


ALGORITMOS = {"1": ("Burbuja", burbuja), "2": ("Insercion", insercion),
              "3": ("Seleccion", seleccion), "4": ("Quicksort", quicksort),
              "5": ("Mergesort", mergesort)}


def crear_datos(tipo, n):
    if tipo == "1":
        return [random.randint(0, 999) for _ in range(n)]
    if tipo == "2":
        return list(range(1, n + 1))
    if tipo == "3":
        return list(range(n, 0, -1))
    return [random.randint(0, 9) for _ in range(n)]        # con repetidos


def esta_ordenada(a):
    return all(a[i] <= a[i + 1] for i in range(len(a) - 1))


def ejecutar(nombre, funcion, datos, mostrar_lista):
    t0 = time.perf_counter()
    res, comp = funcion(datos)
    dt = (time.perf_counter() - t0) * 1000
    ok = esta_ordenada(res) and sorted(res) == sorted(datos)
    if mostrar_lista:
        print(f"\n{nombre}: {res}")
    print(f"{nombre:<10} | comparaciones: {comp:>8} | tiempo: {dt:>9.3f} ms | "
          f"verificacion: {'Correcto' if ok else 'ERROR'}")


def main():
    print("TIPO DE DATOS\n 1. Aleatorios\n 2. Ascendentes\n 3. Descendentes\n 4. Con repetidos")
    tipo = input("Seleccione el tipo: ").strip()
    try:
        n = int(input("Cantidad de elementos (ej. 12 o 2000): ").strip())
    except ValueError:
        n = 12
    random.seed(42)                      # mismos datos en cada ejecucion
    datos = crear_datos(tipo, max(n, 1))
    print("\nDatos originales:", datos if len(datos) <= 30 else f"{len(datos)} elementos")
    while True:
        print("\nMETODO DE ORDENACION")
        for k, (nom, _) in ALGORITMOS.items():
            print(f" {k}. {nom}")
        print(" 6. Ejecutar todos y comparar\n 0. Salir")
        op = input("Seleccione una opcion: ").strip()
        if op == "0":
            print("Fin del programa.")
            break
        if op == "6":
            print()
            for nom, f in ALGORITMOS.values():
                ejecutar(nom, f, datos, False)
        elif op in ALGORITMOS:
            nom, f = ALGORITMOS[op]
            ejecutar(nom, f, datos, len(datos) <= 30)
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()
