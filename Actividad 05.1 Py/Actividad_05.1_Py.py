# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import messagebox
import os
from datetime import datetime


def validar_campos():
    nombre = entry_nombre.get().strip()
    apellidos = entry_apellidos.get().strip()
    edad = entry_edad.get().strip()
    estatura = entry_estatura.get().strip()
    telefono = entry_telefono.get().strip()
    genero = genero_var.get()

    # Nombre (solo letras y espacios)
    if not nombre.replace(" ", "").isalpha():
        messagebox.showerror("Error", "Nombre inválido (solo letras)")
        return False

    # Apellidos
    if not apellidos.replace(" ", "").isalpha():
        messagebox.showerror("Error", "Apellidos inválidos (solo letras)")
        return False

    # Edad
    if not edad.isdigit():
        messagebox.showerror("Error", "Edad inválida (solo números)")
        return False

    if int(edad) < 1 or int(edad) > 120:
        messagebox.showerror("Error", "Edad fuera de rango (1-120)")
        return False

    # Estatura (permitimos decimal)
    if not estatura.replace(".", "", 1).isdigit():
        messagebox.showerror("Error", "Estatura inválida (ej: 1.75)")
        return False

    if float(estatura) < 0.5 or float(estatura) > 2.5:
        messagebox.showerror("Error", "Estatura fuera de rango")
        return False

    # Teléfono (exactamente 10 dígitos)
    if not telefono.isdigit() or len(telefono) != 10:
        messagebox.showerror("Error", "Teléfono debe tener 10 dígitos")
        return False

    # Género
    if genero == "":
        messagebox.showwarning("Error", "Seleccione un género")
        return False

    return True


def guardar_datos():
    if not validar_campos():
        return

    ruta = os.path.join(
        os.path.expanduser("~"),
        "Documents",
        "RegistrosUsuarios.txt"
    )

    datos = (
        f"Fecha: {datetime.now()}\n"
        f"Nombre: {entry_nombre.get()}\n"
        f"Apellidos: {entry_apellidos.get()}\n"
        f"Edad: {entry_edad.get()}\n"
        f"Estatura: {entry_estatura.get()}\n"
        f"Telefono: {entry_telefono.get()}\n"
        f"Genero: {genero_var.get()}\n"
        "-----------------------------------\n"
    )

    with open(ruta, "a", encoding="utf-8") as archivo:
        archivo.write(datos)

    messagebox.showinfo("Éxito", "Datos guardados correctamente")
    limpiar_campos()


def limpiar_campos():
    entry_nombre.delete(0, tk.END)
    entry_apellidos.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    entry_estatura.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    genero_var.set("")


# INTERFAZ
ventana = tk.Tk()
ventana.title("Registro de Usuario")
ventana.geometry("400x450")
ventana.resizable(False, False)

tk.Label(ventana, text="Registro de Usuario",
         font=("Arial", 16, "bold")).pack(pady=10)

frame = tk.Frame(ventana)
frame.pack(pady=10)

tk.Label(frame, text="Nombre").grid(row=0, column=0)
entry_nombre = tk.Entry(frame)
entry_nombre.grid(row=0, column=1)

tk.Label(frame, text="Apellidos").grid(row=1, column=0)
entry_apellidos = tk.Entry(frame)
entry_apellidos.grid(row=1, column=1)

tk.Label(frame, text="Edad").grid(row=2, column=0)
entry_edad = tk.Entry(frame)
entry_edad.grid(row=2, column=1)

tk.Label(frame, text="Estatura (ej: 1.75)").grid(row=3, column=0)
entry_estatura = tk.Entry(frame)
entry_estatura.grid(row=3, column=1)

tk.Label(frame, text="Teléfono").grid(row=4, column=0)
entry_telefono = tk.Entry(frame)
entry_telefono.grid(row=4, column=1)

tk.Label(frame, text="Género").grid(row=5, column=0)
genero_var = tk.StringVar()

tk.Radiobutton(frame, text="Hombre",
               variable=genero_var,
               value="Masculino").grid(row=5, column=1)

tk.Radiobutton(frame, text="Mujer",
               variable=genero_var,
               value="Femenino").grid(row=6, column=1)

tk.Button(ventana, text="Guardar",
          command=guardar_datos,
          bg="green", fg="white").pack(pady=5)

tk.Button(ventana, text="Limpiar",
          command=limpiar_campos).pack(pady=5)

tk.Button(ventana, text="Salir",
          command=ventana.quit,
          bg="red", fg="white").pack(pady=5)

ventana.mainloop()