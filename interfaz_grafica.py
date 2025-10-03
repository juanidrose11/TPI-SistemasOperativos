import customtkinter as ctk #libreria para interfaz grafica custom
import tkinter #libreria para interfaz grafica
from tkinter import filedialog #libreria para abrir archivos
import lector_csv as lector #importa el modulo lector_csv.py
import procesos as p #importa el modulo procesos.py
import particiones as part #importa el modulo particiones.py
import cpu

def iniciar_interfaz():
    proc_nuevos = list
    #configuracion de la ventana principal
    ctk.set_appearance_mode("system")  # modo de color (system, dark, ligth)
    ctk.set_default_color_theme("lavender.json")  # tema de color (es el archivo json)
    ventana = ctk.CTk() #color de fondo de la ventana
    ventana.title("Simulador") #titulo de la ventana
    ventana.geometry("1024x680") #tamaño de la ventana cuando no esta en zoom
    ventana.after(1, lambda: ventana.state('zoomed')) #espera y luego pone en pantalla grande

    #cargar los procesos en la subventana
    def mostrar_procesos(procesos):
        # limpia los widgets anteriores (excepto el título)
        for widget in subventana_procesos.winfo_children():
            if widget != titulo_procesos:
              widget.destroy()
        # muestra cada proceso como un label, uno debajo del otro
        for i, proceso in enumerate(procesos):
            fila = ctk.CTkLabel(
                subventana_procesos,
                text=str(proceso),
                font=("Segoe UI Variable Display Semib", 14),
                anchor="center",
                width=320
            )
            fila.place(x=10, y=50 + i*30)  # espaciado vertical

    #cargar particiones en su subventana
    def mostrar_particiones(particiones):
        # elimina particiones anteriores
        for widget in subventana_particiones.winfo_children():
            if widget != titulo_particiones:
                widget.destroy()
        # agrega cada particion como un label
        for i, particion in enumerate(particiones):
            fila = ctk.CTkLabel(
                subventana_particiones, 
                text=str(particion),
                font=("Segoe UI Variable Display Semib", 18), 
                anchor="center",
                width=320
            )
            fila.place(x=10, y=50 + i*30)
            
    #cargar cpu en su subventana
    def mostrar_cpu(proc_cargado):
        # elimina cpu anteriores
        for widget in subventana_cpu.winfo_children():
            if widget != titulo_cpu:
                widget.destroy()
        # agrega cada particion como un label
        for i, proc_cargado in enumerate(proc_cargado):
            fila = ctk.CTkLabel(
                subventana_cpu, 
                text=str(proc_cargado),
                font=("Segoe UI Variable Display Semib", 18), 
                anchor="center",
                width=320
            )
            fila.place(x=10, y=50 + i*30)

    #boton para iniciar simulacion
    def boton_simular():
        cpu.simulador(proc_nuevos,Particiones)
        proc_cargado = cpu.simulador(proc_nuevos,Particiones)
        mostrar_cpu(proc_cargado)
        
    boton_simular = ctk.CTkButton(ventana, text="🚀 Simular", command=boton_simular,font=("Segoe UI Variable Display Semib", 16),width=200,height=50)
    boton_simular.place(x=1000, y=20)

    #boton para abrir archivo
    def boton_abrir():
        rutaArchivo = filedialog.askopenfilename(title="abrir archivo", filetypes=[("Archivos CSV", "*.csv")]) #title es para el titulo de la ventana, filetypes es para filtrar los tipos de archivos
        if rutaArchivo:
            filasProcesos = lector.lector_csv(rutaArchivo) #lista de procesos leidos del archivo csv
            mostrar_procesos(filasProcesos)
            proc_nuevos = filasProcesos
            p.cargar_procesos(filasProcesos) #carga los procesos en la lista de procesos nuevos
            
            
    boton_abrir = ctk.CTkButton(ventana, text="📁  Abrir archivo CSV", command=boton_abrir,font=("Segoe UI Variable Display Semib", 16),width=200,height=50) #se pone la funcion sin parentesis para que no se ejecute al iniciar la ventana
    boton_abrir.place(x=20, y=20)
    
    #subventana para mostrar los procesos
    subventana_procesos = ctk.CTkFrame(ventana, width=360, height=380, corner_radius=10) #subventana para mostrar los procesos
    subventana_procesos.place(x=20, y=80)
    #titulo de la subventana
    titulo_procesos = ctk.CTkLabel(subventana_procesos, text="📟  Procesos", font=("Segoe UI Variable Display Semib", 20))
    titulo_procesos.place(x=10, y=10)

    #subventana para mostrar las particiones
    subventana_particiones = ctk.CTkFrame(ventana, width=360, height=200, corner_radius=10) #subventana para mostrar las particiones
    subventana_particiones.place(x=20, y=480)
    mostrar_particiones(part.cargar_particiones())
    Particiones = part.cargar_particiones()
    #titulo de la subventana
    titulo_particiones = ctk.CTkLabel(subventana_particiones, text="⌸  Particiones", font=("Segoe UI Variable Display Semib", 20))
    titulo_particiones.place(x=10, y=10)

    #subventana de cpu
    subventana_cpu = ctk.CTkFrame(ventana, width=360, height=200, corner_radius=10) #subventana para mostrar la cpu
    subventana_cpu.place(x=1000, y=80)
    #titulo de la subventana
    titulo_cpu = ctk.CTkLabel(subventana_cpu, text="💻  CPU", font=("Segoe UI Variable Display Semib", 20))
    titulo_cpu.place(x=10, y=10)
    
    #este es para abrir la ventana (todo tiene que estar antess 
    ventana.mainloop()
    
iniciar_interfaz()