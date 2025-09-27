from dataclasses import dataclass, field #libreria para trabajar con clases
import time 
from enum import Enum 
import tkinter # libreria para interfaz grafica
import csv
#Definicion de estructuras 
@dataclass 

#Ambiente 
class Estado(Enum): 
    nuevo= 'Nuevo'
    listo= 'Listo'
    suspendido= 'Suspendido'
    ejecutandose = 'Ejecutandose' 
    terminado = 'Terminado'


class Proceso:
    def __init__(self, idproceso, tiempo_arr, tiempo_irr, tamaño):
        self.idproceso = idproceso
        self.tiempo_arr = tiempo_arr   # tiempo de arrivo
        self.tiempo_irr = tiempo_irr   # tiempo de irrupcion
        self.tiempo_res = tiempo_irr   # tiempo restante
        self.tiempo_espera = 0   # tiempo de espera
        self.idPart = None           # partición asignada
        self._estado = Estado.nuevo
        self.tamaño = None 

    # Es para controlar estados que sean validos, como si solo pudiera tomar ciertos valores fijos, como si feura una constante 
    @property
    def Estado(self):
        return self._estado

    @Estado.setter
    def Estado(self, value):
        if isinstance(value, Estado):
            self._estado = value
        elif isinstance(value, str) and value in Estado._value2member_map_:
            self._estado = Estado(value)
        else:
            raise ValueError(f"Estado inválido: {value}")
       
        print(f"[INFO] Proceso {self.idproceso} cambió a estado {self._estado.value}") #Informar que cambio de estado 

class Particion: 
    def __init__(self, par_id, tamaño): #solamente lo que el objeto recibira como parametro
        self.par_id  = par_id  
        self.tamaño =  int(tamaño) 
        self.id_proceso = None 
        self.frag_int= 0 #fragmentacion interna
    

def cargar_archivo(RutaArchivo):
    def col(i): 
        return lector.fieldnames[i]

    with open(str(RutaArchivo), newline='',encoding='utf-8') as archivoL:
        lector = csv.DictReader(archivoL, delimiter=',')  
    filasProcesos= list(lector)

def cargar_procesos():                 #Instanciar objetos de procesos
   procesosNuevos=[]
   i=1 
   for i in range(len(filasProcesos)):
       p= Proceso(idproceso= filasProcesos[i][col(0)], tiempo_arr= int(filasProcesos[i][col(1)]),  tiempo_irr= int(filasProcesos[i][col(2)]), tamaño= int(filasProcesos[i][col(3)]))
       procesosNuevos.append(p)
    return procesosNuevos

def cargar_particiones(): 
    Part1= Particion(par_id=1, tamaño= 250)
    Part2= Particion(par_id=2, tamaño= 150)
    Part3= Particion(par_id=3, tamaño= 50)
    return [Part1, Part2, Part3]


#----------------------------PROCESO--------------------------------------
#P= Particion(par_id=1, tamaño= 500)
cargar_archivo(procesos.csv)
cargar_procesos()
# print(Part1.__dict__ ,'/n', P1.__dict__, 
