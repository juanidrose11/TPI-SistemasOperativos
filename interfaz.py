import tkinter #libreria para interfaz grafica
from tkinter import filedialog #libreria para abrir archivos
import lector_csv as lector #importa el modulo lector_csv.py
import procesos as p #importa el modulo procesos.py

def iniciar_interfaz():
    #ventana de abrir archivo
    def abrir_archivo():
        rutaArchivo = filedialog.askopenfilename(title="abrir archivo", filetypes=[("Archivos CSV", "*.csv")]) #title es para el titulo de la ventana, filetypes es para filtrar los tipos de archivos
        if rutaArchivo:
            filasProcesos = lector.lector_csv(rutaArchivo) #lista de procesos leidos del archivo csv
            mostrar_procesos(filasProcesos)
            p.cargar_procesos(filasProcesos) #carga los procesos en la lista de procesos

    def mostrar_procesos(procesos):
        # elimina procesos anteriores
        for widget in subventana_procesos.winfo_children():
            if widget != titulo:
                widget.destroy()
        # agrega cada proceso como un label
        for proceso in procesos:
            lbl = tkinter.Label(subventana_procesos, text=str(proceso), bg="#3e3e3e", fg="white", font=("Segoe UI Variable Display Semib", 12), anchor="w")
            lbl.pack(fill="x", padx=10, pady=2)

    #configuracion de la ventana
    ventana = tkinter.Tk()
    ventana.title("Simulador") #titulo de la ventana
    ventana.geometry("1280x720") #tamaño de la ventana
    ventana.configure(bg="#2e2e2e")#color gris oscuro de la ventana

    #agregar boton a la ventana
    boton_abrir = tkinter.Button(ventana, text="📁  Abrir archivo CSV", command=abrir_archivo) #se pone la funcion sin parentesis para que no se ejecute al iniciar la ventana
    boton_abrir.pack(pady=20)
    # poner boton a la izquierda
    boton_abrir.place(x=20, y=20)

    #estilo del boton
    boton_abrir.configure(bg="#A259FF", fg="white", font=("Segoe UI Variable Display Semib", 12), padx=10, pady=5, borderwidth=0, relief="flat")
    boton_abrir.bind("<Enter>", lambda e: boton_abrir.configure(bg="#BE6EEF")) #cambia el color del boton cuando se aprieta el boton
    boton_abrir.bind("<Leave>", lambda e: boton_abrir.configure(bg="#A259FF")) #vuelve al color original despues de terminar de apretar

    #subventana del titulo de procesos
    titulo_procesos = tkinter.Frame(ventana, bg="#3e3e3e", width=450, height=30) #color gris oscuro mas claro
    titulo_procesos.place(x=20, y=70) #posicion de la subventana
    titulo_procesos.configure(highlightbackground="black", highlightthickness=1)#borde de la subventana
    titulo = tkinter.Label(titulo_procesos, text="Lista de procesos", bg="#3e3e3e", fg="white", font=("Segoe UI Variable Display Semib", 14)) #titulo de la subventana
    titulo.pack(padx=100, pady=5)

    #subventana de procesos
    subventana_procesos = tkinter.Frame(ventana, bg="#3e3e3e", width=450, height=300) #color gris oscuro mas claro
    subventana_procesos.place(x=20, y=120) #posicion de la subventana
    subventana_procesos.configure(highlightbackground="black", highlightthickness=1)#borde de la subventana

    #este es para abrir la ventana (todo tiene que estar antess 
    ventana.mainloop()
