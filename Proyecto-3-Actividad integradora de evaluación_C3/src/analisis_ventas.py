import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox
import os

# --- CONFIGURACIÓN DE DATOS ---
try:
    # Obtiene la ruta de la carpeta donde está guardado este script .py
    ruta_actual = os.path.dirname(os.path.abspath(__file__))
    # Une esa ruta con el nombre del archivo CSV para que siempre lo encuentre
    ruta_csv = os.path.join(ruta_actual, "ventas_tecnologia.csv")
    
    # Lee el archivo CSV y lo convierte en un 'DataFrame' (una tabla inteligente)
    df = pd.read_csv(ruta_csv)
    
    # Crea una columna nueva llamada "ingresos" multiplicando cantidad por precio
    df["ingresos"] = df["cantidad"] * df["precio_unitario"]
    
    # Suma las cantidades vendidas agrupándolas por nombre de producto
    ventas_producto = df.groupby("producto")["cantidad"].sum()
    
    # Define el orden de los meses para que la gráfica no salga desordenada
    orden_meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"]
    # Agrupa ventas por mes y las ordena según la lista anterior
    ventas_mes = df.groupby("mes")["cantidad"].sum().reindex(orden_meses)

except Exception as e:
    # Si algo falla (no hay archivo, por ejemplo), muestra el error y cierra
    print(f"Error al cargar datos: {e}")
    exit()

# --- FUNCIONES DE LAS GRÁFICAS ---
def grafica_barras():
    plt.figure("Ventas por Producto", figsize=(8, 5))
    ventas_producto.plot(kind='bar', color='skyblue', edgecolor='black')
    plt.title("Unidades Vendidas por Producto")
    plt.xlabel("Producto")
    plt.ylabel("Cantidad")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()

def grafica_lineas():
    plt.figure("Evolución Mensual", figsize=(8, 5))
    ventas_mes.plot(kind='line', marker='o', color='green', linewidth=2)
    plt.title("Tendencia Mensual de Ventas")
    plt.grid(True, linestyle='--')
    plt.tight_layout()
    plt.show()

def grafica_pastel():
    plt.figure("Participación de Mercado", figsize=(7, 7))
    ventas_producto.plot(kind='pie', autopct='%1.1f%%', startangle=140, shadow=True)
    plt.title("Distribución de Ventas")
    plt.ylabel("") 
    plt.show()

def ver_reporte():
    # --- PROCESAMIENTO (Parte III) ---
    producto_estrella = ventas_producto.idxmax()
    producto_menor = ventas_producto.idxmin()
    mes_top = ventas_mes.idxmax()
    ingreso_total = df['ingresos'].sum()

    # --- INTERPRETACIÓN Y TOMA DE DECISIONES (Parte IV) ---
    # Aquí redactamos la información crítica para el usuario
    cuerpo_reporte = (
        f"📊 ANÁLISIS ESTRATÉGICO\n"
        f"------------------------------------------\n"
        f"1. PRODUCTO MÁS IMPORTANTE: {producto_estrella}\n"
        f"   (Es el líder en volumen de ventas).\n\n"
        f"2. INFORMACIÓN CRÍTICA: El mes con mayor actividad \n"
        f"   fue {mes_top}. Se deben alinear esfuerzos logísticos aquí.\n\n"
        f"3. PROMOCIÓN REQUERIDA: El producto '{producto_menor}' \n"
        f"   debería promocionarse más para rotar el inventario.\n\n"
        f"4. TOTAL DE INGRESOS SEMESTRALES: ${ingreso_total:,.2f}"
    )
    
    # Esta línea es la que "muestra en pantalla" la ventana flotante
    messagebox.showinfo("Interpretación de Información", cuerpo_reporte)
# --- INTERFAZ GRÁFICA (MENU) ---
# Crea la ventana principal
root = tk.Tk()
root.title("Panel de Administración de Datos")
root.geometry("400x450") # Ancho x Alto

# Crea un texto (etiqueta) de encabezado
label_titulo = tk.Label(root, text="SISTEMA DE VISUALIZACIÓN", font=("Arial", 14, "bold"))
label_titulo.pack(pady=20) # 'pack' coloca el elemento y 'pady' le da margen

# Diccionario para no repetir el estilo en cada botón
estilo_boton = {"font": ("Arial", 10), "width": 30, "height": 2}

# Crea los botones. El parámetro 'command' le dice qué función ejecutar al hacer clic
tk.Button(root, text=" Ver Ventas por Producto(grafica de barras)", command=grafica_barras, **estilo_boton).pack(pady=10)
tk.Button(root, text=" Ver Evolución Mensual(grafica de lineas)", command=grafica_lineas, **estilo_boton).pack(pady=10)
tk.Button(root, text=" Ver Porcentaje de Ventas(grafica circular)", command=grafica_pastel, **estilo_boton).pack(pady=10)
tk.Button(root, text=" Generar Reporte Ejecutivo", command=ver_reporte, bg="#d1ecf1", **estilo_boton).pack(pady=10)

# Botón especial para cerrar el programa
tk.Button(root, text="Salir", command=root.quit, bg="#f8d7da").pack(pady=20)

# Mantiene la ventana abierta esperando a que el usuario presione un botón
root.mainloop()