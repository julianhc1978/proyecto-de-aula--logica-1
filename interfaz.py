import tkinter as tk
from tkinter import ttk
import json
import os

#------------------------------------------------------------------
#FUNCIONES
#------------------------------------------------------------------
RUTA_DATOS = "datos.json"

def cargar_datos():
#carga todos los datos desde el archivo json
    if os.path.exists(RUTA_DATOS):
        with open(RUTA_DATOS, "r", encoding="utf-8") as archivo:
            try:
                return json.load(archivo)
            except json.JSONDecodeError:
                return {"facultades": [], "programas": [], "estudiantes": [], "solicitudes": []}
    else:
        # Si no existe, crea estructura vacía
        return {"facultades": [], "programas": [], "estudiantes": [], "solicitudes": []}

def guardar_datos(datos):
    #guarda todo el diccionario completo en el archivo json
    with open(RUTA_DATOS, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4)



def agregar_facultad():
    datos = cargar_datos()
    codigo = entrada_codigo_facultad.get()
    nombre = entrada_nombre_facultad.get()

    if not codigo or not nombre:
        print("Faltan datos.")
        return

    for f in datos["facultades"]:
        if f["codigo"] == codigo:
            print("Ya existe esa facultad.")
            return

    datos["facultades"].append({"codigo": codigo, "nombre": nombre})
    guardar_datos(datos)
    print("Facultad agregada.")

def eliminar_facultad():
    datos = cargar_datos()
    codigo = entrada_codigo_facultad.get()
    datos["facultades"] = [f for f in datos["facultades"] if f["codigo"] != codigo]
    guardar_datos(datos)
    print("Facultad eliminada (si existía).")


def agregar_programa():
    datos = cargar_datos()
    codigo = entrada_codigo_programa.get()
    nombre = entrada_nombre_programa.get()
    facultad = entrada_codigo_facultad_p.get()

    if not codigo or not nombre or not facultad:
        print("Faltan datos.")
        return

    for p in datos["programas"]:
        if p["codigo"] == codigo:
            print("Ya existe ese programa.")
            return

    datos["programas"].append({"codigo": codigo, "nombre": nombre, "facultad": facultad})
    guardar_datos(datos)
    print("Programa agregado.")

def eliminar_programa():
    datos = cargar_datos()
    codigo = entrada_codigo_programa.get()
    datos["programas"] = [p for p in datos["programas"] if p["codigo"] != codigo]
    guardar_datos(datos)
    print("Programa eliminado (si existía).")


def agregar_estudiante():
    datos = cargar_datos()
    nuevo = {
        "codigo": entry_est_codigo.get(),
        "nombre": entry_est_nombre.get(),
        "apellido": entry_est_apellido.get(),
        "tdoc": entry_est_tdoc.get(),
        "ndoc": entry_est_ndoc.get(),
        "telefono": entry_est_tel.get(),
        "facultad": entry_est_fac.get(),
        "programa": entry_est_prog.get(),
        "estado": entry_est_estado.get()
    }

    if not nuevo["codigo"] or not nuevo["nombre"]:
        print("Faltan datos del estudiante.")
        return

    for e in datos["estudiantes"]:
        if e["codigo"] == nuevo["codigo"]:
            print("El estudiante ya existe.")
            return

    datos["estudiantes"].append(nuevo)
    guardar_datos(datos)
    print("Estudiante agregado.")

def eliminar_estudiante():
    datos = cargar_datos()
    codigo = entry_est_codigo.get()
    datos["estudiantes"] = [e for e in datos["estudiantes"] if e["codigo"] != codigo]
    guardar_datos(datos)
    print("Estudiante eliminado (si existía).")



def registrar_solicitud():
    datos = cargar_datos()
    codigo = entry_sol_codigo.get()

    # Verificar estudiante válido
    estudiante = next((e for e in datos["estudiantes"]
                       if e["codigo"] == codigo and e["estado"].lower() == "egresado no graduado"), None)
    if not estudiante:
        print("El estudiante no existe o no cumple el estado.")
        return

    # Verificar que no tenga otra solicitud
    for s in datos["solicitudes"]:
        if s["codigo_est"] == codigo:
            print("Ya existe una solicitud para este estudiante.")
            return

    solicitud = {
        "codigo_est": codigo,
        "multas": entry_sol_multas.get(),
        "trabajo_grado": entry_sol_tg.get(),
        "extension": entry_sol_ext.get(),
        "ingles": entry_sol_ing.get(),
        "financiero": entry_sol_fin.get(),
        "cartera": entry_sol_cart.get(),
        "terminacion": entry_sol_term.get(),
        "saber_pro": entry_sol_sp.get(),
        "cumple": False
    }

    datos["solicitudes"].append(solicitud)
    guardar_datos(datos)
    print("Solicitud registrada.")




def validar_solicitudes():
    datos = cargar_datos()

    for s in datos["solicitudes"]:
        if (s["multas"].lower() == "no" and
            s["trabajo_grado"].lower() == "aprobado" and
            s["extension"].lower() == "no" and
            s["ingles"].lower() == "aprobado" and
            s["financiero"].lower() == "aprobado" and
            s["cartera"].lower() == "aprobado" and
            s["saber_pro"].lower() == "presentado"):
            s["cumple"] = True
        else:
            s["cumple"] = False

    guardar_datos(datos)
    print("Validación de solicitudes completada.")


#----------------------------------------------------------------------
# Configuración de la ventana
#----------------------------------------------------------------
ventana = tk.Tk()
ventana.title("gestión")#añade el titulo de la ventana
ventana.geometry("700x600")#controla el tamaño de la ventana
ventana.resizable(True, True)#permite expandir la ventana

#----------------------------------------------------------------------------
# Notebook con pestañas
#-------------------------------------------------------------------------
notebook = ttk.Notebook(ventana)#se crea un 
notebook.pack(expand=True, fill="both")

#-----------------------------------------------------------------------------
# Creación de las pestañas
#--------------------------------------------------------------------------
pestaña1 = ttk.Frame(notebook)
pestaña2 = ttk.Frame(notebook)
pestaña3 = ttk.Frame(notebook)
pestaña4 = ttk.Frame(notebook)
pestaña5 = ttk.Frame(notebook)

#----------------------------------------------------------------
# Añadir pestañas al notebook
#---------------------------------------------------------------------------
#el .add añade al notebook la pestaña creada
notebook.add(pestaña1, text="facultad")
notebook.add(pestaña2, text="programa")
notebook.add(pestaña3, text="estudiante")
notebook.add(pestaña4, text="solicitudes")
notebook.add(pestaña5, text="reportes")

# ----------------------------------------------------------
# PESTAÑA 1 – FACULTAD
# ----------------------------------------------------------
#el .Label crea etiquetas
label1 = tk.Label(pestaña1, text="Gestión facultad", font=("Arial", 20), bg="linen")
label1.grid(column=3, row=1)
#el .grid organiza los cosas por fila y columna
codigo_facultad = tk.Label(pestaña1, text="Código de facultad:", font=("arial", 12), bg="linen")
codigo_facultad.grid(row=4, column=2, padx=5, pady=10)

nombre_facultad = tk.Label(pestaña1, text="Nombre de la facultad:", font=("arial", 12), bg="linen")
nombre_facultad.grid(row=5, column=2, padx=5, pady=10)

entrada_codigo_facultad = tk.Entry(pestaña1, width=25)#el width permite controlar la cantidad de caracteres que se ingresara
entrada_codigo_facultad.grid(row=4, column=3, padx=10, pady=10)
#el .entry permite al usuario ingresar informacion
entrada_nombre_facultad = tk.Entry(pestaña1, width=25)
entrada_nombre_facultad.grid(row=5, column=3, padx=10, pady=10)

boton_agregar_facultad = tk.Button(pestaña1, text="Agregar facultad", font=("arial", 11), bg="linen",command=agregar_facultad)
boton_agregar_facultad.grid(row=7, column=2)

boton_eliminar_facultad = tk.Button(pestaña1, text="Eliminar facultad", font=("arial", 11), bg="linen",command=eliminar_facultad)
boton_eliminar_facultad.grid(row=7, column=3)

# ----------------------------------------------------------
# PESTAÑA 2 – PROGRAMA
# ----------------------------------------------------------

label2 = tk.Label(pestaña2, text="Gestión programa", font=("Arial", 20), bg="linen")
label2.grid(column=3, row=1)

codigo_programa = tk.Label(pestaña2, text="Código de programa:", font=("arial", 12), bg="linen")
codigo_programa.grid(row=4, column=2, padx=5, pady=10)

nombre_programa = tk.Label(pestaña2, text="Nombre del programa:", font=("arial", 12), bg="linen")
nombre_programa.grid(row=5, column=2, padx=5, pady=10)

codigo_facultad_p = tk.Label(pestaña2, text="Código facultad:", font=("arial", 12), bg="linen")
codigo_facultad_p.grid(row=6, column=2, padx=5, pady=10)#el pady y el padx controla el espacion de relleno

entrada_codigo_programa = tk.Entry(pestaña2, width=25)
entrada_codigo_programa.grid(row=4, column=3, padx=10, pady=10)

entrada_nombre_programa = tk.Entry(pestaña2, width=25)
entrada_nombre_programa.grid(row=5, column=3, padx=10, pady=10)

entrada_codigo_facultad_p = tk.Entry(pestaña2, width=25)
entrada_codigo_facultad_p.grid(row=6, column=3, padx=10, pady=10)

boton_agregar_programa = tk.Button(pestaña2, text="Agregar programa", font=("arial", 11), bg="linen",command=agregar_programa)
boton_agregar_programa.grid(row=8, column=2)

boton_eliminar_programa = tk.Button(pestaña2, text="Eliminar programa", font=("arial", 11), bg="linen",command=eliminar_programa)
boton_eliminar_programa.grid(row=8, column=3)

# ----------------------------------------------------------
# PESTAÑA 3 – ESTUDIANTE
# ----------------------------------------------------------

label3 = tk.Label(pestaña3, text="Gestión estudiantes", font=("Arial", 20), bg="linen")
label3.grid(column=3, row=1)

label_est_codigo = tk.Label(pestaña3, text="Código:", font=("arial", 12), bg="linen")
label_est_codigo.grid(row=3, column=2, pady=5)
entry_est_codigo = tk.Entry(pestaña3, width=25)
entry_est_codigo.grid(row=3, column=3, pady=5)

label_est_nombre = tk.Label(pestaña3, text="Nombre:", font=("arial", 12), bg="linen")
label_est_nombre.grid(row=4, column=2, pady=5)
entry_est_nombre = tk.Entry(pestaña3, width=25)
entry_est_nombre.grid(row=4, column=3, pady=5)

label_est_apellido = tk.Label(pestaña3, text="Apellido:", font=("arial", 12), bg="linen")
label_est_apellido.grid(row=5, column=2, pady=5)
entry_est_apellido = tk.Entry(pestaña3, width=25)
entry_est_apellido.grid(row=5, column=3, pady=5)

label_est_tdoc = tk.Label(pestaña3, text="Tipo documento:", font=("arial", 12), bg="linen")
label_est_tdoc.grid(row=6, column=2, pady=5)
entry_est_tdoc = tk.Entry(pestaña3, width=25)
entry_est_tdoc.grid(row=6, column=3, pady=5)

label_est_ndoc = tk.Label(pestaña3, text="Número documento:", font=("arial", 12), bg="linen")
label_est_ndoc.grid(row=7, column=2, pady=5)
entry_est_ndoc = tk.Entry(pestaña3, width=25)
entry_est_ndoc.grid(row=7, column=3, pady=5)

label_est_tel = tk.Label(pestaña3, text="Teléfono:", font=("arial", 12), bg="linen")
label_est_tel.grid(row=8, column=2, pady=5)
entry_est_tel = tk.Entry(pestaña3, width=25)
entry_est_tel.grid(row=8, column=3, pady=5)

label_est_fac = tk.Label(pestaña3, text="Facultad:", font=("arial", 12), bg="linen")
label_est_fac.grid(row=9, column=2, pady=5)
entry_est_fac = tk.Entry(pestaña3, width=25)
entry_est_fac.grid(row=9, column=3, pady=5)

label_est_prog = tk.Label(pestaña3, text="Programa:", font=("arial", 12), bg="linen")
label_est_prog.grid(row=10, column=2, pady=5)
entry_est_prog = tk.Entry(pestaña3, width=25)
entry_est_prog.grid(row=10, column=3, pady=5)

label_est_estado = tk.Label(pestaña3, text="Estado:", font=("arial", 12), bg="linen")
label_est_estado.grid(row=11, column=2, pady=5)
entry_est_estado = tk.Entry(pestaña3, width=25)
entry_est_estado.grid(row=11, column=3, pady=5)

#-----------------------------------------------------------------------------------
# Botones estudiante
#-------------------------------------------------------------------------------
boton_est_agregar = tk.Button(pestaña3, text="Agregar", font=("arial", 11), bg="linen",command=agregar_estudiante)
boton_est_agregar.grid(row=12, column=2, pady=10)

boton_est_buscar = tk.Button(pestaña3, text="Buscar", font=("arial", 11), bg="linen")
boton_est_buscar.grid(row=12, column=3, pady=10)

boton_est_eliminar = tk.Button(pestaña3, text="Eliminar", font=("arial", 11), bg="linen",command=eliminar_estudiante)
boton_est_eliminar.grid(row=13, column=2, pady=10)

# ----------------------------------------------------------
# PESTAÑA 4 – SOLICITUDES
# ----------------------------------------------------------
label4 = tk.Label(pestaña4, text="Solicitudes", font=("Arial", 20), bg="linen")
label4.grid(column=3, row=1)

label_sol_codigo = tk.Label(pestaña4, text="Código estudiante:", font=("arial", 12), bg="linen")
label_sol_codigo.grid(row=3, column=2, pady=5)
entry_sol_codigo = tk.Entry(pestaña4, width=25)
entry_sol_codigo.grid(row=3, column=3, pady=5)

label_sol_multas = tk.Label(pestaña4, text="Multas:", font=("arial", 12), bg="linen")
label_sol_multas.grid(row=4, column=2, pady=5)
entry_sol_multas = tk.Entry(pestaña4, width=25)
entry_sol_multas.grid(row=4, column=3, pady=5)

label_sol_tg = tk.Label(pestaña4, text="Trabajo grado:", font=("arial", 12), bg="linen")
label_sol_tg.grid(row=5, column=2, pady=5)
entry_sol_tg = tk.Entry(pestaña4, width=25)
entry_sol_tg.grid(row=5, column=3, pady=5)

label_sol_ext = tk.Label(pestaña4, text="Extensión:", font=("arial", 12), bg="linen")
label_sol_ext.grid(row=6, column=2, pady=5)
entry_sol_ext = tk.Entry(pestaña4, width=25)
entry_sol_ext.grid(row=6, column=3, pady=5)

label_sol_ing = tk.Label(pestaña4, text="Inglés:", font=("arial", 12), bg="linen")
label_sol_ing.grid(row=7, column=2, pady=5)
entry_sol_ing = tk.Entry(pestaña4, width=25)
entry_sol_ing.grid(row=7, column=3, pady=5)

label_sol_fin = tk.Label(pestaña4, text="Financiero:", font=("arial", 12), bg="linen")
label_sol_fin.grid(row=8, column=2, pady=5)
entry_sol_fin = tk.Entry(pestaña4, width=25)
entry_sol_fin.grid(row=8, column=3, pady=5)

label_sol_cart = tk.Label(pestaña4, text="Cartera:", font=("arial", 12), bg="linen")
label_sol_cart.grid(row=9, column=2, pady=5)
entry_sol_cart = tk.Entry(pestaña4, width=25)
entry_sol_cart.grid(row=9, column=3, pady=5)

label_sol_term = tk.Label(pestaña4, text="Terminación:", font=("arial", 12), bg="linen")
label_sol_term.grid(row=10, column=2, pady=5)
entry_sol_term = tk.Entry(pestaña4, width=25)
entry_sol_term.grid(row=10, column=3, pady=5)

label_sol_sp = tk.Label(pestaña4, text="Saber Pro:", font=("arial", 12), bg="linen")
label_sol_sp.grid(row=11, column=2, pady=5)
entry_sol_sp = tk.Entry(pestaña4, width=25)
entry_sol_sp.grid(row=11, column=3, pady=5)

#------------------------------------------------------------------------
# Botones solicitudes
#-----------------------------------------------------------------------
boton_sol_registrar = tk.Button(pestaña4, text="Registrar solicitud", font=("arial", 11), bg="linen",command=registrar_solicitud)
boton_sol_registrar.grid(row=12, column=2, pady=10)

boton_sol_validar = tk.Button(pestaña4, text="Validar solicitudes", font=("arial", 11), bg="linen",command=validar_solicitudes)
boton_sol_validar.grid(row=12, column=3, pady=10)

# ----------------------------------------------------------
# PESTAÑA 5 – REPORTES
# ----------------------------------------------------------

label5 = tk.Label(pestaña5, text="Reportes", font=("Arial", 20), bg="linen")
label5.grid(column=3, row=1)

boton_reporte_general = tk.Button(pestaña5, text="Mostrar reporte general", font=("arial", 12), bg="linen")
boton_reporte_general.grid(row=3, column=3, pady=20)

ventana.mainloop()

