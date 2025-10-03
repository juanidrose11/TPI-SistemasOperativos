#modulo para los procesos
from dataclasses import dataclass #libreria para trabajar con clases
import time #libreria para trabajar con tiempo
from enum import Enum #libreria para trabajar con enumeraciones

#Definicion de estructuras

#clase para los estados de los procesos
class Estado(Enum):
    nuevo= 'Nuevo'
    listo= 'Listo'
    suspendido= 'Suspendido'
    ejecutandose = 'Ejecutandose' 
    terminado = 'Terminado'

@dataclass
class Proceso:#clase para los procesos
    idproceso: str
    tiempo_arr: int
    tiempo_irr: int
    tamaño: int
    def __post_init__(self):
        self.tiempo_res = self.tiempo_irr
        self.tiempo_espera = 0
        self.idPart = None
        self._estado = Estado.nuevo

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

#funcioj para cargar procesos nuevos desde el archivo CSV
def cargar_procesos(filasProcesos):
    listaProcesos= [] 
    for i in range(1, len(filasProcesos)): #comenzar en 1 para evitar la fila de encabezado 
        idproceso= filasProcesos[i][0]
        tiempo_arr= int(filasProcesos[i][1])
        tiempo_irr= int(filasProcesos[i][2])
        tamaño= int(filasProcesos[i][3])
        proceso= Proceso(idproceso, tiempo_arr, tiempo_irr, tamaño)
        listaProcesos.append(proceso)
    for i in range(len(listaProcesos)):
        print(listaProcesos[i].idproceso, listaProcesos[i].tiempo_arr, listaProcesos[i].tiempo_irr, listaProcesos[i].tamaño, listaProcesos[i].Estado.value)
    return list(listaProcesos)