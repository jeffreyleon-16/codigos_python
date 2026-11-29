# ==========================================
# PRACTICA 5: DETECTOR PROBABILISTA DE FRAUDES BANCARIOS
# TEMA: ALGORITMOS PROBABILISTAS
# Modelo: probabilidades condicionales (Naive Bayes simplificado)
# ==========================================
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import csv
import os
from datetime import datetime

# ==========================================
# 1. VARIABLES GLOBALES
# ==========================================
# Carpeta donde esta este programa (ahi se guardan los archivos)
carpeta = os.path.dirname(os.path.abspath(__file__))
archivo_historial = os.path.join(carpeta, "historial_fraudes.csv")
archivo_reporte = os.path.join(carpeta, "reporte_sospechosas.txt")

# Cada analisis se guarda asi:
# [numero, cliente, monto, hora, frecuencia, ubicacion, probabilidad, riesgo]
historial = []

# Probabilidad inicial: de cada 100 operaciones, 10 son fraude (supuesto)
prob_fraude_inicial = 0.10
prob_no_fraude_inicial = 0.90

# Probabilidades condicionales P(dato | Fraude)
# Cada grupo suma 1.0
p_monto_fraude = {"Bajo": 0.10, "Medio": 0.30, "Alto": 0.60}
p_hora_fraude = {"Normal": 0.25, "Noche": 0.25, "Madrugada": 0.50}
p_frec_fraude = {"Normal": 0.20, "Alta": 0.30, "Muy alta": 0.50}
p_ubic_fraude = {"Habitual": 0.15, "Otra ciudad": 0.25, "Extranjero": 0.60}

# Probabilidades condicionales P(dato | No fraude)
p_monto_normal = {"Bajo": 0.65, "Medio": 0.28, "Alto": 0.07}
p_hora_normal = {"Normal": 0.85, "Noche": 0.10, "Madrugada": 0.05}
p_frec_normal = {"Normal": 0.80, "Alta": 0.15, "Muy alta": 0.05}
p_ubic_normal = {"Habitual": 0.85, "Otra ciudad": 0.12, "Extranjero": 0.03}

# Colores del indicador de riesgo
color_bajo = "#6fcf7f"
color_medio = "#ffc04d"
color_alto = "#ff6b6b"


# ==========================================
# 2. FUNCIONES DEL MODELO PROBABILISTA
# ==========================================
def clasificar_monto(monto):
    if monto < 500:
        return "Bajo"
    if monto <= 3000:
        return "Medio"
    return "Alto"


def clasificar_hora(hora):
    if hora >= 0 and hora <= 5:
        return "Madrugada"
    if hora >= 22:
        return "Noche"
    return "Normal"


def clasificar_frecuencia(movimientos):
    if movimientos <= 3:
        return "Normal"
    if movimientos <= 7:
        return "Alta"
    return "Muy alta"


def calcular_probabilidad(monto_cat, hora_cat, frec_cat, ubic_cat):
    # Probabilidad de que los datos aparezcan si ES fraude
    datos_fraude = (p_monto_fraude[monto_cat] * p_hora_fraude[hora_cat] *
                    p_frec_fraude[frec_cat] * p_ubic_fraude[ubic_cat])
    # Probabilidad de que los datos aparezcan si NO es fraude
    datos_normal = (p_monto_normal[monto_cat] * p_hora_normal[hora_cat] *
                    p_frec_normal[frec_cat] * p_ubic_normal[ubic_cat])

    # Teorema de Bayes
    numerador_fraude = prob_fraude_inicial * datos_fraude
    numerador_normal = prob_no_fraude_inicial * datos_normal
    probabilidad = numerador_fraude / (numerador_fraude + numerador_normal)

    # Lineas con el detalle del calculo (para mostrar en pantalla)
    detalle = []
    detalle.append("Probabilidades condicionales (Fraude / No fraude):")
    detalle.append("  Monto " + monto_cat + ": " + str(p_monto_fraude[monto_cat]) + " / " + str(p_monto_normal[monto_cat]))
    detalle.append("  Hora " + hora_cat + ": " + str(p_hora_fraude[hora_cat]) + " / " + str(p_hora_normal[hora_cat]))
    detalle.append("  Frecuencia " + frec_cat + ": " + str(p_frec_fraude[frec_cat]) + " / " + str(p_frec_normal[frec_cat]))
    detalle.append("  Ubicacion " + ubic_cat + ": " + str(p_ubic_fraude[ubic_cat]) + " / " + str(p_ubic_normal[ubic_cat]))
    detalle.append("P(Fraude) inicial: " + str(prob_fraude_inicial))
    detalle.append("Numerador Fraude: " + str(round(numerador_fraude, 6)))
    detalle.append("Numerador No fraude: " + str(round(numerador_normal, 6)))
    return probabilidad, detalle


def clasificar_riesgo(probabilidad):
    # probabilidad va de 0 a 1
    if probabilidad < 0.30:
        return "Bajo"
    if probabilidad < 0.70:
        return "Medio"
    return "Alto"


# ==========================================
# 3. FUNCIONES DEL HISTORIAL (ARCHIVO)
# ==========================================
def guardar_fila(fila):
    # Agrega un analisis al final del archivo
    archivo = open(archivo_historial, "a", newline="", encoding="utf-8")
    escritor = csv.writer(archivo, delimiter=";")
    escritor.writerow(fila)
    archivo.close()


def cargar_historial():
    # Lee los analisis guardados la ultima vez
    if not os.path.exists(archivo_historial):
        return
    archivo = open(archivo_historial, "r", newline="", encoding="utf-8")
    lector = csv.reader(archivo, delimiter=";")
    for linea in lector:
        if len(linea) == 8:
            try:
                fila = [int(linea[0]), linea[1], float(linea[2]), int(linea[3]),
                        int(linea[4]), linea[5], float(linea[6]), linea[7]]
                historial.append(fila)
            except ValueError:
                pass
    archivo.close()


# ==========================================
# 4. FUNCIONES DE LA INTERFAZ
# ==========================================
def actualizar_tabla():
    # Borra la tabla y la llena con el historial
    for fila in tabla.get_children():
        tabla.delete(fila)
    for f in historial:
        tabla.insert("", tk.END, values=(f[0], f[1], "S/ " + str(round(f[2], 2)), str(f[3]) + ":00",
                                         f[4], f[5], str(f[6]) + " %", f[7]), tags=(f[7],))
    # Ir al ultimo analisis
    if len(historial) > 0:
        tabla.yview_moveto(1)


def mostrar_indicador(probabilidad, riesgo):
    # probabilidad esta en porcentaje (0 a 100)
    lienzo_riesgo.delete("all")
    if riesgo == "Bajo":
        color = color_bajo
    elif riesgo == "Medio":
        color = color_medio
    else:
        color = color_alto
    # Barra gris de fondo y barra de color segun la probabilidad
    lienzo_riesgo.create_rectangle(10, 10, 410, 50, outline="gray", fill="#eeeeee")
    ancho = 10 + 400 * probabilidad / 100
    lienzo_riesgo.create_rectangle(10, 10, ancho, 50, outline="", fill=color)
    lienzo_riesgo.create_text(210, 30, text="RIESGO " + riesgo.upper() + " (" + str(probabilidad) + " %)",
                              font=("Arial", 14, "bold"), fill="black")


def analizar_riesgo():
    # 1. Leer y validar los datos del formulario
    cliente = caja_cliente.get().strip()
    if cliente == "":
        messagebox.showwarning("Aviso", "Escribe el nombre del cliente.")
        return
    try:
        monto = float(caja_monto.get())
    except ValueError:
        messagebox.showwarning("Aviso", "El monto debe ser un numero.")
        return
    if monto <= 0:
        messagebox.showwarning("Aviso", "El monto debe ser mayor que 0.")
        return
    try:
        hora = int(caja_hora.get())
    except ValueError:
        messagebox.showwarning("Aviso", "La hora debe ser un numero entero (0 a 23).")
        return
    if hora < 0 or hora > 23:
        messagebox.showwarning("Aviso", "La hora debe estar entre 0 y 23.")
        return
    try:
        movimientos = int(caja_frecuencia.get())
    except ValueError:
        messagebox.showwarning("Aviso", "Los movimientos deben ser un numero entero.")
        return
    if movimientos < 0:
        messagebox.showwarning("Aviso", "Los movimientos no pueden ser negativos.")
        return
    ubicacion = lista_ubicacion.get()
    if ubicacion == "":
        messagebox.showwarning("Aviso", "Elige la ubicacion del cliente.")
        return

    # 2. Clasificar cada dato en su categoria
    monto_cat = clasificar_monto(monto)
    hora_cat = clasificar_hora(hora)
    frec_cat = clasificar_frecuencia(movimientos)

    # 3. Calcular la probabilidad de fraude
    probabilidad, detalle = calcular_probabilidad(monto_cat, hora_cat, frec_cat, ubicacion)
    porcentaje = round(probabilidad * 100, 2)
    riesgo = clasificar_riesgo(probabilidad)

    # 4. Guardar en el historial (memoria y archivo)
    numero = len(historial) + 1
    fila = [numero, cliente, monto, hora, movimientos, ubicacion, porcentaje, riesgo]
    historial.append(fila)
    guardar_fila(fila)

    # 5. Mostrar resultados
    mostrar_indicador(porcentaje, riesgo)
    actualizar_tabla()
    area_texto.delete("1.0", tk.END)
    area_texto.insert(tk.END, "---------- ANALISIS N° " + str(numero) + " ----------\n")
    area_texto.insert(tk.END, "Cliente: " + cliente + "\n")
    area_texto.insert(tk.END, "Categorias detectadas:\n")
    area_texto.insert(tk.END, "  Monto S/ " + str(monto) + " -> " + monto_cat + "\n")
    area_texto.insert(tk.END, "  Hora " + str(hora) + ":00 -> " + hora_cat + "\n")
    area_texto.insert(tk.END, "  " + str(movimientos) + " movimientos -> " + frec_cat + "\n")
    area_texto.insert(tk.END, "  Ubicacion -> " + ubicacion + "\n\n")
    for linea in detalle:
        area_texto.insert(tk.END, linea + "\n")
    area_texto.insert(tk.END, "\nP(Fraude | datos) = " + str(porcentaje) + " %\n")
    area_texto.insert(tk.END, "NIVEL DE RIESGO: " + riesgo.upper() + "\n")


def clave_probabilidad(fila):
    return fila[6]


def generar_reporte():
    # Transacciones sospechosas = riesgo Medio o Alto
    sospechosas = []
    for f in historial:
        if f[7] == "Alto" or f[7] == "Medio":
            sospechosas.append(f)
    if len(sospechosas) == 0:
        messagebox.showinfo("Reporte", "No hay transacciones sospechosas en el historial.")
        return

    # Ordenar de mayor a menor probabilidad
    sospechosas.sort(key=clave_probabilidad, reverse=True)

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
    lineas = []
    lineas.append("========================================")
    lineas.append("   REPORTE DE TRANSACCIONES SOSPECHOSAS")
    lineas.append("========================================")
    lineas.append("Fecha: " + fecha)
    lineas.append("Operaciones analizadas: " + str(len(historial)))
    lineas.append("Operaciones sospechosas (riesgo Medio o Alto): " + str(len(sospechosas)))
    lineas.append("")
    for f in sospechosas:
        lineas.append("Operacion N° " + str(f[0]) + " | Cliente: " + f[1])
        lineas.append("  Monto: S/ " + str(round(f[2], 2)) + " | Hora: " + str(f[3]) + ":00 | Movimientos: " + str(f[4]))
        lineas.append("  Ubicacion: " + f[5])
        lineas.append("  Probabilidad de fraude: " + str(f[6]) + " % -> RIESGO " + f[7].upper())
        lineas.append("")
    texto = "\n".join(lineas)

    area_texto.delete("1.0", tk.END)
    area_texto.insert(tk.END, texto)

    archivo = open(archivo_reporte, "w", encoding="utf-8")
    archivo.write(texto)
    archivo.close()
    messagebox.showinfo("Reporte", "Reporte guardado en:\n" + archivo_reporte)


def ver_graficos():
    if len(historial) == 0:
        messagebox.showinfo("Graficos", "Primero analiza al menos una operacion.")
        return

    # Contar operaciones por nivel de riesgo
    bajos = 0
    medios = 0
    altos = 0
    for f in historial:
        if f[7] == "Bajo":
            bajos = bajos + 1
        elif f[7] == "Medio":
            medios = medios + 1
        else:
            altos = altos + 1

    # Datos de las ultimas 15 operaciones
    numeros = []
    probabilidades = []
    colores = []
    for f in historial[-15:]:
        numeros.append(str(f[0]))
        probabilidades.append(f[6])
        if f[7] == "Bajo":
            colores.append(color_bajo)
        elif f[7] == "Medio":
            colores.append(color_medio)
        else:
            colores.append(color_alto)

    # Ventana nueva para los graficos
    ventana_graficos = tk.Toplevel(ventana)
    ventana_graficos.title("Graficos estadisticos")
    figura = Figure(figsize=(10, 4), dpi=100)

    # Grafico 1: cantidad de operaciones por nivel de riesgo
    grafico1 = figura.add_subplot(121)
    grafico1.bar(["Bajo", "Medio", "Alto"], [bajos, medios, altos],
                 color=[color_bajo, color_medio, color_alto])
    grafico1.set_title("Operaciones por nivel de riesgo")
    grafico1.set_ylabel("Cantidad")

    # Grafico 2: probabilidad de fraude de cada operacion
    grafico2 = figura.add_subplot(122)
    grafico2.bar(numeros, probabilidades, color=colores)
    grafico2.axhline(30, color="gray", linestyle="--")
    grafico2.axhline(70, color="gray", linestyle="--")
    grafico2.set_ylim(0, 100)
    grafico2.set_title("Probabilidad de fraude por operacion")
    grafico2.set_xlabel("N° de operacion")
    grafico2.set_ylabel("Probabilidad (%)")

    figura.tight_layout()
    lienzo = FigureCanvasTkAgg(figura, master=ventana_graficos)
    lienzo.draw()
    lienzo.get_tk_widget().pack()


def borrar_historial():
    if len(historial) == 0:
        messagebox.showinfo("Aviso", "El historial ya esta vacio.")
        return
    respuesta = messagebox.askyesno("Confirmar", "Se borraran todos los analisis guardados. Continuar?")
    if respuesta == False:
        return
    historial.clear()
    if os.path.exists(archivo_historial):
        os.remove(archivo_historial)
    actualizar_tabla()
    lienzo_riesgo.delete("all")
    area_texto.delete("1.0", tk.END)


# ==========================================
# 5. VENTANA PRINCIPAL
# ==========================================
ventana = tk.Tk()
ventana.title("Detector Probabilista de Fraudes Bancarios")
ventana.geometry("900x820")

titulo = tk.Label(ventana, text="DETECTOR DE FRAUDES BANCARIOS", font=("Arial", 18, "bold"))
titulo.pack(pady=8)

# --- Formulario de ingreso ---
marco_formulario = tk.Frame(ventana)
marco_formulario.pack(pady=5)

tk.Label(marco_formulario, text="Cliente:").grid(row=0, column=0, sticky="e", padx=5, pady=3)
caja_cliente = tk.Entry(marco_formulario, width=25)
caja_cliente.grid(row=0, column=1, padx=5, pady=3)

tk.Label(marco_formulario, text="Monto (S/):").grid(row=0, column=2, sticky="e", padx=5, pady=3)
caja_monto = tk.Entry(marco_formulario, width=15)
caja_monto.grid(row=0, column=3, padx=5, pady=3)

tk.Label(marco_formulario, text="Hora (0 a 23):").grid(row=1, column=0, sticky="e", padx=5, pady=3)
caja_hora = tk.Entry(marco_formulario, width=10)
caja_hora.grid(row=1, column=1, sticky="w", padx=5, pady=3)

tk.Label(marco_formulario, text="Movimientos en 24 h:").grid(row=1, column=2, sticky="e", padx=5, pady=3)
caja_frecuencia = tk.Entry(marco_formulario, width=10)
caja_frecuencia.grid(row=1, column=3, sticky="w", padx=5, pady=3)

tk.Label(marco_formulario, text="Ubicacion:").grid(row=2, column=0, sticky="e", padx=5, pady=3)
lista_ubicacion = ttk.Combobox(marco_formulario, values=["Habitual", "Otra ciudad", "Extranjero"],
                               state="readonly", width=22)
lista_ubicacion.grid(row=2, column=1, padx=5, pady=3)

boton_analizar = tk.Button(marco_formulario, text="Analizar Riesgo", command=analizar_riesgo)
boton_analizar.grid(row=2, column=2, columnspan=2, pady=3)

# --- Indicador visual de nivel de riesgo ---
lienzo_riesgo = tk.Canvas(ventana, width=420, height=60)
lienzo_riesgo.pack(pady=5)

# --- Historial de operaciones ---
tk.Label(ventana, text="Historial de operaciones", font=("Arial", 12, "bold")).pack()
marco_tabla = tk.Frame(ventana)
marco_tabla.pack()

tabla = ttk.Treeview(marco_tabla, columns=("n", "cliente", "monto", "hora", "mov", "ubicacion", "prob", "riesgo"),
                     show="headings", height=7)
tabla.heading("n", text="N°")
tabla.heading("cliente", text="Cliente")
tabla.heading("monto", text="Monto")
tabla.heading("hora", text="Hora")
tabla.heading("mov", text="Mov.")
tabla.heading("ubicacion", text="Ubicacion")
tabla.heading("prob", text="Prob. fraude")
tabla.heading("riesgo", text="Riesgo")
tabla.column("n", width=40, anchor="center")
tabla.column("cliente", width=170)
tabla.column("monto", width=100, anchor="center")
tabla.column("hora", width=60, anchor="center")
tabla.column("mov", width=50, anchor="center")
tabla.column("ubicacion", width=110, anchor="center")
tabla.column("prob", width=100, anchor="center")
tabla.column("riesgo", width=80, anchor="center")
tabla.tag_configure("Bajo", background="#e3f6e7")
tabla.tag_configure("Medio", background="#fff1d6")
tabla.tag_configure("Alto", background="#ffdede")
tabla.pack(side=tk.LEFT)

barra_tabla = tk.Scrollbar(marco_tabla, command=tabla.yview)
barra_tabla.pack(side=tk.RIGHT, fill=tk.Y)
tabla.config(yscrollcommand=barra_tabla.set)

# --- Botones ---
marco_botones = tk.Frame(ventana)
marco_botones.pack(pady=8)
tk.Button(marco_botones, text="Ver Graficos", command=ver_graficos).grid(row=0, column=0, padx=8)
tk.Button(marco_botones, text="Reporte de Sospechosas", command=generar_reporte).grid(row=0, column=1, padx=8)
tk.Button(marco_botones, text="Borrar Historial", command=borrar_historial).grid(row=0, column=2, padx=8)

# --- Area de resultados ---
tk.Label(ventana, text="Resultados", font=("Arial", 12, "bold")).pack()
marco_texto = tk.Frame(ventana)
marco_texto.pack()
area_texto = tk.Text(marco_texto, width=100, height=13)
area_texto.pack(side=tk.LEFT)
barra_texto = tk.Scrollbar(marco_texto, command=area_texto.yview)
barra_texto.pack(side=tk.RIGHT, fill=tk.Y)
area_texto.config(yscrollcommand=barra_texto.set)

# Cargar el historial guardado y mostrarlo
cargar_historial()
actualizar_tabla()

ventana.mainloop()
