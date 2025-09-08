# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox
ventana = tk.Tk()
ventana.title("Conversor basico de temperatura")

# --- Funciones auxiliares ---
def set_entry(entry, value):
    """Borra e inserta un valor redondeado en un Entry."""
    entry.delete(0, tk.END)
    entry.insert(0, str(round(value, 2)))

def Calcular_temps():
    entradas = {
        "C": tbCelsius.get().strip(),
        "F": tbFarenheit.get().strip(),
        "K": tbKelvin.get().strip()
    }
    llenos = [k for k, v in entradas.items() if v]

    if not llenos:
        messagebox.showwarning("Advertencia", "Debe ingresar un valor en un campo.")
        return
    if len(llenos) > 1:
        messagebox.showwarning("Advertencia", "Ingrese solo un valor a la vez.")
        return

    try:
        if "C" in llenos:
            ce = float(entradas["C"])
            fa = (ce * 9/5) + 32
            ke = ce + 273.15
        elif "F" in llenos:
            fa = float(entradas["F"])
            ce = (fa - 32) * 5/9
            ke = ce + 273.15
        else:  # "K"
            ke = float(entradas["K"])
            ce = ke - 273.15
            fa = (ce * 9/5) + 32

        set_entry(tbCelsius, ce)
        set_entry(tbFarenheit, fa)
        set_entry(tbKelvin, ke)

    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numericos validos.")

def Limpiar():
    for tb in (tbCelsius, tbFarenheit, tbKelvin):
        tb.delete(0, tk.END)
    messagebox.showinfo("Limpieza", "Se borraron los valores de los campos.")

tk.Label(ventana, text="Celsius:").grid(row=0, column=0, padx=10, pady=10)
tk.Label(ventana, text="Fahrenheit:").grid(row=1, column=0, padx=10, pady=10)
tk.Label(ventana, text="Kelvin:").grid(row=2, column=0, padx=10, pady=10)

tbCelsius = tk.Entry(ventana)
tbFarenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFarenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

btnCalcular = tk.Button(ventana, text="Calcular", command=Calcular_temps)
btnLimpiar = tk.Button(ventana, text="Limpiar", command=Limpiar)

btnCalcular.grid(row=3, column=0, columnspan=2, pady=10)
btnLimpiar.grid(row=4, column=0, columnspan=2, pady=10)

ventana.mainloop()
