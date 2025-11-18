#modulo main
import sys
import os
import memoria
import interfaz_grafica

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(os.path.dirname(__file__)) 
    return os.path.join(base_path, relative_path)

#INICIO DEL PROGRAMA#
memoria.cargar_particiones() #crea las particiones
interfaz_grafica.iniciar_interfaz(memoria.Particiones,resource_path)