# principal.py

import tkinter as ventana
from usuario import Usuario
from carro import Carro
from parqueadero import RegistroParqueadero

# lista global de registros
registros = []
usuario_actual = None

# -------- funciones de usuario/carros simples --------
def guardar_usuario():
    global usuario_actual
    ced = entry_cedula.get().strip()
    nom = entry_nombre.get().strip()
    tip = tipo_var.get().strip()
    if not (ced and nom and tip):
        status_label.config(text="Llena todos los campos de usuario.")
        return
    usuario_actual = Usuario(ced, nom, tip)
    status_label.config(text="Usuario guardado")
    entry_cedula.delete(0, ventana.END)
    entry_nombre.delete(0, ventana.END)
    # tipo_var no se elimina para mantener elección



def registrar_carro():
    if usuario_actual is None:
        status_label.config(text="Registra primero un usuario.")
        return
    placa = entry_placa.get().strip()
    tipo_c = entry_tipocarro.get().strip()
    color = entry_color.get().strip()
    fecha = entry_fecha.get().strip()
    hora = entry_hora.get().strip()
    puesto_val = entry_puesto.get().strip()
    if not (placa and tipo_c and color and fecha and hora and puesto_val):
        status_label.config(text="Llena todos los campos (incluyendo fecha/hora/puesto).")
        return
    carro = Carro(placa, tipo_c, color)
    registro = RegistroParqueadero(usuario_actual, carro, puesto_val)
    registro.fecha_entrada = fecha
    registro.hora_entrada = hora
    # estado quedará "Entrada" hasta que se pulse dar_salida
    registros.append(registro)
    actualizar_tabla()
    status_label.config(text="Carro registrado")
    entry_placa.delete(0, ventana.END)
    entry_tipocarro.delete(0, ventana.END)
    entry_color.delete(0, ventana.END)
    entry_fecha.delete(0, ventana.END)
    entry_hora.delete(0, ventana.END)
    entry_puesto.delete(0, ventana.END)


def actualizar_tabla():
    text_tabla.delete(1.0, ventana.END)
    header = "Cédula | Nombre | TipoUsuario | Placa | TipoCarro | Color | Puesto | Fecha | Hora | Salida | Estado | Salió?\n"
    text_tabla.insert(ventana.END, header)
    text_tabla.insert(ventana.END, "-" * 100 + "\n")
    for r in registros:
        line = (f"{r.get_usuario().get_cedula()} | {r.get_usuario().get_nombre()} | {r.get_usuario().get_tipo_usuario()} | "
                f"{r.get_carro().get_placa()} | {r.get_carro().get_tipo_carro()} | {r.get_carro().get_color()} | "
                f"{r.get_puesto()} | {r.get_fecha_entrada()} | {r.get_hora_entrada()} | "
                f"{r.get_hora_salida() or ''} | {r.get_estado()} | {r.salida}\n")
        text_tabla.insert(ventana.END, line)


# -------- interfaz básica --------
root = ventana.Tk()
root.title("Parqueadero básico")
root.configure(bg="#fafafa")  # color de fondo principal

# sección usuario
frame_usuario = ventana.LabelFrame(root, text="Usuario", bg="#e0f7fa", fg="#006064", bd=2, relief="groove")
frame_usuario.pack(fill="x", padx=5, pady=5)

ventana.Label(frame_usuario, text="Cédula:", bg="#e0f7fa", font=(None, 10, 'bold')).grid(row=0, column=0, sticky='w')
entry_cedula = ventana.Entry(frame_usuario, bd=2, relief='sunken')
entry_cedula.grid(row=0, column=1, pady=2)

ventana.Label(frame_usuario, text="Nombre:", bg="#e0f7fa", font=(None, 10, 'bold')).grid(row=1, column=0, sticky='w')
entry_nombre = ventana.Entry(frame_usuario, bd=2, relief='sunken')
entry_nombre.grid(row=1, column=1, pady=2)

ventana.Label(frame_usuario, text="Tipo:", bg="#e0f7fa", font=(None, 10, 'bold')).grid(row=2, column=0, sticky='nw')
tipo_var = ventana.StringVar(value="Cliente")  # valor inicial
# grupo de radio buttons dentro de un pequeño frame para mejor control
tipo_frame = ventana.Frame(frame_usuario, bg="#e0f7fa")
tipo_frame.grid(row=2, column=1, pady=2)
rb_cliente = ventana.Radiobutton(tipo_frame, text="Cliente", variable=tipo_var,
                                  value="Cliente", bg="#e0f7fa", selectcolor="#b2ebf2",
                                  activebackground="#b2ebf2")
rb_admin = ventana.Radiobutton(tipo_frame, text="Administrador", variable=tipo_var,
                                 value="Administrador", bg="#e0f7fa", selectcolor="#b2ebf2",
                                 activebackground="#b2ebf2")
rb_cliente.pack(side='left', padx=5)
rb_admin.pack(side='left', padx=5)

ventana.Button(frame_usuario, text="Guardar", command=guardar_usuario).grid(row=3, column=0, columnspan=2, pady=5)

# sección carro
frame_carro = ventana.LabelFrame(root, text="Registro carro", bg="#fff9c4", fg="#33691e", bd=3, relief="ridge", padx=5, pady=5)
frame_carro.pack(fill="x", padx=5, pady=5)

ventana.Label(frame_carro, text="Placa:", bg="#fff9c4", fg="#33691e", font=(None, 10, 'bold')).grid(row=0, column=0, sticky='w')
entry_placa = ventana.Entry(frame_carro, bd=2, relief='sunken', bg='#fafafa', width=20)
entry_placa.grid(row=0, column=1, pady=3, padx=3)

ventana.Label(frame_carro, text="Tipo carro:", bg="#fff9c4", fg="#33691e", font=(None, 10, 'bold')).grid(row=1, column=0, sticky='w')
entry_tipocarro = ventana.Entry(frame_carro, bd=2, relief='sunken', bg='#fafafa', width=20)
entry_tipocarro.grid(row=1, column=1, pady=3, padx=3)

ventana.Label(frame_carro, text="Color:", bg="#fff9c4", fg="#33691e", font=(None, 10, 'bold')).grid(row=2, column=0, sticky='w')
entry_color = ventana.Entry(frame_carro, bd=2, relief='sunken', bg='#fafafa', width=20)
entry_color.grid(row=2, column=1, pady=3, padx=3)



ventana.Button(frame_carro, text="Registrar", command=registrar_carro, bg="#aed581", activebackground="#9ccc65", fg="#2e7d32", font=(None, 10, 'bold'), width=16).grid(row=4, column=0, columnspan=2, pady=6)

# sección parqueadero
frame_parqueadero = ventana.LabelFrame(root, text="Parqueadero", bg="#e0f7fa", fg="#006064", bd=2, relief="groove", padx=5, pady=5)
frame_parqueadero.pack(fill="x", padx=5, pady=5)
# campos sencillos: fecha, hora y puesto
ventana.Label(frame_parqueadero, text="Fecha:", bg="#e0f7fa").grid(row=0, column=0, sticky='w')
entry_fecha = ventana.Entry(frame_parqueadero, bd=1)
entry_fecha.grid(row=0, column=1, pady=2, padx=2)

ventana.Label(frame_parqueadero, text="Hora:", bg="#e0f7fa").grid(row=1, column=0, sticky='w')
entry_hora = ventana.Entry(frame_parqueadero, bd=1)
entry_hora.grid(row=1, column=1, pady=2, padx=2)

ventana.Label(frame_parqueadero, text="Puesto:", bg="#e0f7fa").grid(row=2, column=0, sticky='w')
entry_puesto = ventana.Entry(frame_parqueadero, bd=1)
entry_puesto.grid(row=2, column=1, pady=2, padx=2)



# sección mostrar tabla
frame_tabla = ventana.LabelFrame(root, text="Mostrar tabla", bg="#ffe0b2", fg="#1a237e", bd=2, relief="groove", padx=5, pady=5)
frame_tabla.pack(fill="both", expand=True, padx=5, pady=5)

# widget sencillo para marcar salida por placa
salida_frame = ventana.Frame(root, bg="#ffe0b2")
salida_frame.pack(fill="x", padx=5, pady=2)
ventana.Label(salida_frame, text="Placa para salida:", bg="#ffe0b2").grid(row=0, column=0)
entry_salida_placa = ventana.Entry(salida_frame, bd=1)
entry_salida_placa.grid(row=0, column=1, padx=3)
ventana.Button(salida_frame, text="Dar salida", command=lambda: dar_salida(), bg="#ff8a65").grid(row=0, column=2, padx=3)

text_tabla = ventana.Text(frame_tabla, height=10, bg="#fff3e0", fg="#000000", font=(None,9))
scroll = ventana.Scrollbar(frame_tabla, command=text_tabla.yview)
text_tabla.configure(yscrollcommand=scroll.set)
text_tabla.pack(side='left', fill="both", expand=True)
scroll.pack(side='right', fill='y')

# botón para recargar manualmente los registros
ventana.Button(frame_tabla, text="Mostrar registros", command=actualizar_tabla, bg="#64b5f6", width=15).pack(pady=4)

# función para marcar salida

def dar_salida():
    placa_buscar = entry_salida_placa.get().strip()
    if not placa_buscar:
        status_label.config(text="Escribe una placa para dar salida.")
        return
    for r in registros:
        if r.get_carro().get_placa() == placa_buscar and not r.salida:
            r.registrar_salida()
            status_label.config(text=f"Salida registrada para {placa_buscar}")
            actualizar_tabla()
            entry_salida_placa.delete(0, ventana.END)
            return
    status_label.config(text="Registro no encontrado o ya salió.")

# etiqueta de estado simple (sin usar messagebox)
status_label = ventana.Label(root, text="", fg="red", bg="#ffe0b2", font=(None, 9, 'italic'))
status_label.pack(fill="x", pady=2)

ventana.mainloop()

