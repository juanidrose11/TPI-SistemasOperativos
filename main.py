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
        self.tamaño = tamaño 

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
    
def cargar_archivo():
    with open('procesos.csv', newline='',encoding='utf-8') as archivoL:
        lector = csv.reader(archivoL, delimiter=',')  
        filasProcesos= list(lector)
    return filasProcesos

filasProcesos=cargar_archivo() 

def cargar_procesos(filasProcesos):
    listaProcesos= [] 
    for i in range(1, len(filasProcesos)): #comenzar en 1 para evitar la fila de encabezado 
        idproceso= filasProcesos[i][0]
        tiempo_arr= int(filasProcesos[i][1])
        tiempo_irr= int(filasProcesos[i][2])
        tamaño= int(filasProcesos[i][3])
        proceso= Proceso(idproceso, tiempo_arr, tiempo_irr, tamaño)
        listaProcesos.append(proceso)
    return list(listaProcesos)

ProcesosNuevos= cargar_procesos(filasProcesos) #Procesos cargados desde el archivo CSV

for i in range(len(ProcesosNuevos)):
    print(ProcesosNuevos[i].idproceso, ProcesosNuevos[i].tiempo_arr, ProcesosNuevos[i].tiempo_irr, ProcesosNuevos[i].tamaño, ProcesosNuevos[i].Estado.value)