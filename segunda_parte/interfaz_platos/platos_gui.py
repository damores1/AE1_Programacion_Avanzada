import tkinter as tk
from tkinter import messagebox

# Función que se ejecuta cuando se presiona el botón
def agregar_plato():
    nombre = entry_nombre.get()
    region = entry_region.get()

    if nombre == "" or region == "":
        messagebox.showwarning("Advertencia", "Todos los campos son obligatorios")
    else:
        lista_platos.insert(tk.END, f"{nombre} - {region}")
        entry_nombre.delete(0, tk.END)
        entry_region.delete(0, tk.END)

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Gestión de Platos Típicos del Ecuador")
ventana.geometry("400x400")

# Etiquetas y campos
tk.Label(ventana, text="Nombre del Plato").pack()
entry_nombre = tk.Entry(ventana)
entry_nombre.pack()

tk.Label(ventana, text="Región").pack()
entry_region = tk.Entry(ventana)
entry_region.pack()

# Botón con evento
btn_agregar = tk.Button(ventana, text="Agregar Plato", command=agregar_plato)
btn_agregar.pack(pady=10)

# Lista de platos
lista_platos = tk.Listbox(ventana)
lista_platos.pack(fill=tk.BOTH, expand=True)

# Ejecutar la aplicación
ventana.mainloop()
