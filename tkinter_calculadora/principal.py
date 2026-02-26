import tkinter as ventana
from usuario import Usuario
from numero import Numero
from calculadora import Calculadora

def calcular():
    try:
        if not entry_cedula.get() or not entry_nombre.get():
            label_mensaje.config(text="Completa los datos", fg="red")
            return
        calculo = Calculadora(Usuario(entry_cedula.get(), entry_nombre.get()),
                            Numero(float(entry_num1.get()), float(entry_num2.get())),
                            operacion.get())
        registro = f"{calculo.get_usuario().get_cedula()} | {calculo.get_usuario().get_nombre()} | {calculo.get_numero().get_num1()} | {calculo.get_numero().get_num2()} | {operacion.get()} | {calculo.get_resultado()} | {calculo.get_fecha()}"
        text_resultados.config(state="normal")
        text_resultados.insert("end", registro + "\n")
        text_resultados.config(state="disabled")
        label_mensaje.config(text=f"Resultado: {calculo.get_resultado()}", fg="green")
    except ValueError:
        label_mensaje.config(text="Ingresa números válidos", fg="red")

def borrar():
    for entry in [entry_cedula, entry_nombre, entry_num1, entry_num2]:
        entry.delete(0, "end")
    operacion.set("Suma")
    label_mensaje.config(text="")

# Crear ventana
obj_ventana = ventana.Tk()
obj_ventana.title("Calculadora")
obj_ventana.geometry("700x400")
obj_ventana.configure(bg="#1e1e2f")

# SECCIÓN 1 - Datos del Usuario
seccion1 = ventana.LabelFrame(obj_ventana, text="SECCIÓN 1 - Datos del Usuario", bg="#2c2c54", fg="white", font=("Arial", 11, "bold"))
seccion1.pack(fill="x", padx=15, pady=10)
ventana.Label(seccion1, text="Cédula:", bg="#2c2c54", fg="white").grid(row=0, column=0, padx=10, pady=10)
entry_cedula = ventana.Entry(seccion1, width=15)
entry_cedula.grid(row=0, column=1, padx=10)
ventana.Label(seccion1, text="Nombre:", bg="#2c2c54", fg="white").grid(row=0, column=2, padx=10, pady=10)
entry_nombre = ventana.Entry(seccion1, width=20)
entry_nombre.grid(row=0, column=3, padx=10)

# SECCIÓN 2 - Números
seccion2 = ventana.LabelFrame(obj_ventana, text="SECCIÓN 2 - Números", bg="#2c2c54", fg="white", font=("Arial", 11, "bold"))
seccion2.pack(fill="x", padx=15, pady=10)
ventana.Label(seccion2, text="Número 1:", bg="#2c2c54", fg="white").grid(row=0, column=0, padx=10, pady=10)
entry_num1 = ventana.Entry(seccion2, width=15)
entry_num1.grid(row=0, column=1, padx=10)
ventana.Label(seccion2, text="Número 2:", bg="#2c2c54", fg="white").grid(row=0, column=2, padx=10, pady=10)
entry_num2 = ventana.Entry(seccion2, width=15)
entry_num2.grid(row=0, column=3, padx=10)

# SECCIÓN 3 - Operación
seccion3 = ventana.LabelFrame(obj_ventana, text="SECCIÓN 3 - Operación", bg="#2c2c54", fg="white", font=("Arial", 11, "bold"))
seccion3.pack(fill="x", padx=15, pady=10)
operacion = ventana.StringVar(value="Suma")
for i, (ops, color) in enumerate([("Suma", "#2ecc71"), ("Resta", "#e74c3c"), ("Multiplicación", "#3498db"), ("División", "#f1c40f")]):
    ventana.Radiobutton(seccion3, text=ops, variable=operacion, value=ops, bg="#2c2c54", fg=color, selectcolor="#1e1e2f", font=("Arial", 10, "bold")).grid(row=0, column=i, padx=10, pady=10)
ventana.Button(seccion3, text="Calcular", bg="#14dd0d", fg="white", font=("Arial", 10, "bold"), command=calcular).grid(row=0, column=4, padx=5)
ventana.Button(seccion3, text="Borrar", bg="#e74c3c", fg="white", font=("Arial", 10, "bold"), command=borrar).grid(row=0, column=5, padx=5)
label_mensaje = ventana.Label(seccion3, text="", bg="#2c2c54", fg="red", font=("Arial", 9, "bold"))
label_mensaje.grid(row=1, column=0, columnspan=6)

# SECCIÓN 4 - Resultados
seccion4 = ventana.LabelFrame(obj_ventana, text="SECCIÓN 4 - Resultados", bg="#2c2c54", fg="white", font=("Arial", 11, "bold"))
seccion4.pack(fill="both", expand=True, padx=15, pady=10)
text_resultados = ventana.Text(seccion4, height=8, bg="#1e1e2f", fg="white", state="disabled")
text_resultados.pack(fill="both", expand=True)

obj_ventana.mainloop()