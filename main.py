import tkinter as tk
from tkinter import ttk, messagebox

# Crear ventana principal
ventana = tk.Tk()

ventana.title("Registro de Estudiantes")
ventana.geometry("600x700")
ventana.resizable(False, False)

# Título del formulario
titulo = tk.Label(
    ventana,
    text="REGISTRO DE ESTUDIANTES",
    font=("Arial", 18, "bold")
)

titulo.grid(row=0, column=0, columnspan=2, pady=20)
# Campo Nombre
tk.Label(ventana, text="Nombre:").grid(
    row=1, column=0, padx=10, pady=10, sticky="w"
)

entrada_nombre = tk.Entry(ventana, width=35)
entrada_nombre.grid(row=1, column=1, padx=10, pady=10)


# Campo Apellido
tk.Label(ventana, text="Apellido:").grid(
    row=2, column=0, padx=10, pady=10, sticky="w"
)

entrada_apellido = tk.Entry(ventana, width=35)
entrada_apellido.grid(row=2, column=1, padx=10, pady=10)


# Campo Correo electrónico
tk.Label(ventana, text="Correo electrónico:").grid(
    row=3, column=0, padx=10, pady=10, sticky="w"
)

entrada_correo = tk.Entry(ventana, width=35)
entrada_correo.grid(row=3, column=1, padx=10, pady=10)
# Selección de sexo (Radiobutton)

tk.Label(ventana, text="Sexo:").grid(
    row=4, column=0, padx=10, pady=10, sticky="w"
)

sexo = tk.StringVar(value="")

tk.Radiobutton(
    ventana,
    text="Masculino",
    variable=sexo,
    value="Masculino"
).grid(row=4, column=1, sticky="w")

tk.Radiobutton(
    ventana,
    text="Femenino",
    variable=sexo,
    value="Femenino"
).grid(row=5, column=1, sticky="w")
# Selección del turno (Combobox)

tk.Label(
    ventana,
    text="Turno de estudio:"
).grid(row=6, column=0, padx=10, pady=10, sticky="w")

turno = ttk.Combobox(
    ventana,
    values=["Matutino", "Vespertino", "Nocturno"],
    state="readonly",
    width=32
)

turno.grid(row=6, column=1, padx=10, pady=10)
# Intereses del estudiante (Checkbutton)

tk.Label(
    ventana,
    text="Intereses:"
).grid(row=7, column=0, padx=10, pady=10, sticky="w")


programacion = tk.BooleanVar()
diseno = tk.BooleanVar()
tecnologia = tk.BooleanVar()


tk.Checkbutton(
    ventana,
    text="Programación",
    variable=programacion
).grid(row=7, column=1, sticky="w")


tk.Checkbutton(
    ventana,
    text="Diseño gráfico",
    variable=diseno
).grid(row=8, column=1, sticky="w")


tk.Checkbutton(
    ventana,
    text="Tecnología",
    variable=tecnologia
).grid(row=9, column=1, sticky="w")
# Materias del estudiante (Listbox)

tk.Label(
    ventana,
    text="Selecciona tus materias:"
).grid(row=10, column=0, padx=10, pady=10, sticky="w")


materias = tk.Listbox(
    ventana,
    selectmode=tk.MULTIPLE,
    height=5,
    width=32
)

materias.grid(row=10, column=1, padx=10, pady=10)


# Lista de materias
lista_materias = [
    "Programación",
    "Matemáticas",
    "Inglés",
    "Base de datos",
    "Redes"
]

for materia in lista_materias:
    materias.insert(tk.END, materia)
    # Función para registrar estudiantes

def registrar():

    nombre = entrada_nombre.get()
    apellido = entrada_apellido.get()
    correo = entrada_correo.get()

    # Validar campos obligatorios
    if not nombre or not apellido or not correo:
        messagebox.showwarning(
            "Advertencia",
            "Debes completar todos los campos."
        )
        return

    if not sexo.get():
        messagebox.showwarning(
            "Advertencia",
            "Debes seleccionar el sexo."
        )
        return

    if not turno.get():
        messagebox.showwarning(
            "Advertencia",
            "Debes seleccionar un turno."
        )
        return

    # Obtener intereses seleccionados
    intereses = []

    if programacion.get():
        intereses.append("Programación")

    if diseno.get():
        intereses.append("Diseño gráfico")

    if tecnologia.get():
        intereses.append("Tecnología")

    # Obtener materias seleccionadas
    materias_seleccionadas = [
        materias.get(i) for i in materias.curselection()
    ]
    # Mostrar confirmación
    messagebox.showinfo(
        "Registro exitoso",
        f"Nombre: {nombre} {apellido}\n"
        f"Correo: {correo}\n"
        f"Sexo: {sexo.get()}\n"
        f"Turno: {turno.get()}\n"
        f"Intereses: {', '.join(intereses)}\n"
        f"Materias: {', '.join(materias_seleccionadas)}"
    )
    
    
    # Botón para registrar estudiante

tk.Button(
    ventana,
    text="REGISTRAR ESTUDIANTE",
    command=registrar,
    bg="green",
    fg="white",

    font=("Arial", 11, "bold")
).grid(
    row=11,
    column=0,
    columnspan=2,
    pady=20
)
# Mantener abierta la ventana
ventana.mainloop()