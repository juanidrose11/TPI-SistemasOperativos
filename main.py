from dataclasses import dataclass, field #libreria para trabajar con clases
import time #libreria para trabajar con tiempo
from enum import Enum #libreria para trabajar con enumeraciones
import lector_csv as lector #importa el modulo lector_csv.py
import interfaz #importa el modulo interfaz.py

#Definicion de estructuras 
@dataclass

#clase para las particiones
class Particion: 
    def __init__(self, par_id, tamaño): #solamente lo que el objeto recibira como parametro
        self.par_id  = par_id  
        self.tamaño =  int(tamaño) 
        self.id_proceso = None 
        self.frag_int= 0 #fragmentacion interna
        self.estado = 'Libre' #estado de la particion, si esta libre o ocupada

#INICIO#
interfaz.iniciar_interfaz() #inicia la interfaz grafica