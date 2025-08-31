import tkinter as tk
from tkinter import ttk, messagebox

# --- Funciones ---
def calcular_temps(event=None):
    try:
        if tbCelcius.get():
            ce = float(tbCelcius.get())
            fa = (ce * 9 / 5) + 32
            kel = ce + 273.15
            set_entries(ce, fa, kel)

        elif tbFarenheit.get():
            fa = float(tbFarenheit.get())
            ce = (fa - 32) * 5 / 9
            kel = ce + 273.15
            set_entries(ce, fa, kel)

        elif tbKelvin.get():
            kel = float(tbKelvin.get())
            ce = kel - 273.15
            fa = (ce * 9 / 5) + 32
            set_entries(ce, fa, kel)
        else:
            messagebox.showwarning("Advertencia", "Ingrese algun valor para calcular.")

    except ValueError:
        messagebox.showerror("Error", "Ingrese solo valores numericos validos.")

def set_entries(ce, fa, kel):
    tbCelcius.delete(0, tk.END)
    tbCelcius.insert(0, str(round(ce, 2)))
    tbFarenheit.delete(0, tk.END)
    tbFarenheit.insert(0, str(round(fa, 2)))
    tbKelvin.delete(0, tk.END)
    tbKelvin.insert(0, str(round(kel, 2)))

    historial.insert(tk.END, f"C: {round(ce,2)} | F: {round(fa,2)} | K: {round(kel,2)}")

def limpiar(event=None):
    tbCelcius.delete(0, tk.END)
    tbFarenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo("Limpieza", "Campos limpiados.")

def toggle_tema():
    global dark_mode
    dark_mode = not dark_mode
    if dark_mode:
        style.theme_use("clam")
        ventana.configure(bg="#2E2E2E")
        frame.configure(style="Dark.TLabelframe")
        for widget in (lbCelcius, lbFarenheit, lbKelvin):
            widget.configure(background="#2E2E2E", foreground="white")
        btn_tema.configure(text="Modo Claro")
    else:
        style.theme_use("default")
        ventana.configure(bg="SystemButtonFace")
        frame.configure(style="TLabelframe")
        for widget in (lbCelcius, lbFarenheit, lbKelvin):
            widget.configure(background="SystemButtonFace", foreground="black")
        btn_tema.configure(text="Modo Oscuro")

# --- Ventana principal ---
ventana = tk.Tk()
ventana.title("Conversor Avanzado de Temperatura")
ventana.geometry("400x400")
ventana.resizable(False, False)

style = ttk.Style()
dark_mode = False

# --- Frame principal ---
frame = ttk.LabelFrame(ventana, text=" Conversor ")
frame.pack(padx=20, pady=20, fill="x")

# --- Etiquetas y entradas ---
lbCelcius = tk.Label(frame, text="Celsius:")
lbFarenheit = tk.Label(frame, text="Fahrenheit:")
lbKelvin = tk.Label(frame, text="Kelvin:")

lbCelcius.grid(row=0, column=0, padx=10, pady=5, sticky="w")
lbFarenheit.grid(row=1, column=0, padx=10, pady=5, sticky="w")
lbKelvin.grid(row=2, column=0, padx=10, pady=5, sticky="w")

tbCelcius = ttk.Entry(frame)
tbFarenheit = ttk.Entry(frame)
tbKelvin = ttk.Entry(frame)

tbCelcius.grid(row=0, column=1, padx=10, pady=5)
tbFarenheit.grid(row=1, column=1, padx=10, pady=5)
tbKelvin.grid(row=2, column=1, padx=10, pady=5)

# --- Botones ---
btn_calcular = ttk.Button(frame, text="Calcular", command=calcular_temps)
btn_limpiar = ttk.Button(frame, text="Limpiar", command=limpiar)
btn_tema = ttk.Button(frame, text="Modo Oscuro", command=toggle_tema)

btn_calcular.grid(row=3, column=0, padx=10, pady=10)
btn_limpiar.grid(row=3, column=1, padx=10, pady=10)
btn_tema.grid(row=4, column=0, columnspan=2, pady=5)

# --- Historial ---
historial_frame = ttk.LabelFrame(ventana, text=" Historial ")
historial_frame.pack(padx=20, pady=10, fill="both", expand=True)

historial = tk.Listbox(historial_frame, height=8)
historial.pack(fill="both", expand=True, padx=10, pady=10)

# --- Atajos de teclado ---
ventana.bind("<Return>", calcular_temps)
ventana.bind("<Escape>", limpiar)

# --- Loop principal ---
ventana.mainloop()

