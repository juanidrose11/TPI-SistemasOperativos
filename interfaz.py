import tkinter #libreria para interfaz grafica
from tkinter import filedialog #libreria para abrir archivos
import lector_csv as lector #importa el modulo lector_csv.py

#ventana de abrir archivo
def abrir_archivo():
    rutaArchivo = filedialog.askopenfilename(title="abrir archivo", filetypes=[("Archivos CSV", "*.csv")]) #title es para el titulo de la ventana, filetypes es para filtrar los tipos de archivos
    if rutaArchivo:
        lector.lector_csv(rutaArchivo) #llama a la funcion lector_csv del modulo lector_csv.py

#configuracion de la ventana
ventana = tkinter.Tk()
ventana.title("Simulador") #titulo de la ventana
ventana.geometry("800x600") #tamaño de la ventana
ventana.configure(bg="#2e2e2e")#color gris oscuro de la ventana

#agregar boton a la ventana
boton_abrir = tkinter.Button(ventana, text="📁  Abrir archivo CSV", command=abrir_archivo) #se pone la funcion sin parentesis para que no se ejecute al iniciar la ventana
boton_abrir.pack(pady=20)
#estilo del boton
boton_abrir.configure(bg="#7040CF", fg="white", font=("Segoe UI Variable Display Semib", 12), padx=10, pady=5, borderwidth=0, relief="flat")
boton_abrir.bind("<Enter>", lambda e: boton_abrir.configure(bg="#e3dcdcff")) #cambia el color del boton cuando se aprieta el boton
boton_abrir.bind("<Leave>", lambda e: boton_abrir.configure(bg="#7040CF")) #vuelve al color original despues de terminar de apretar

#este es para abrir la ventana (todo tiene que estar antes)
ventana.mainloop()
