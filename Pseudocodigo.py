'''
Accion AsignarMemoria (P: arreglo de procesos):Memoria 

memoria: arreglo de particion[1..4]

particion: registro de 
        IdParticion: N 
        EstadoParticion: {'Ocupado', 'Liberado'}
        TamanoTotal: N  
        TamanoOcupado: N 
        TamanoDisponible: N
        IdProceso: N

p: arreglo de procesos

proceso: registro de 
        IdProceso: N 
        Estado:{'En cola', 'En ejecucion', 'Bloqueado'}
        Tamano: N 
        IdUsuario: AN 
        IdProcesoPadre: N  

tamanoMem: N 

UP: N(1)

Proceso 
    // Cargar procesos --> first fit --> suponemos que ya estan las particiones en el arreglo recibido como parametro
    band=Falso 
    UP=2 
    i=1 
    Mientras band = Falso Hacer 
        Si memoria[UP].Estado = 'Disponible' and memoria[UP].TamanoDisponible = memoria[UP].TamanoTotal AND memoria[UP].TamanoDisponible >= p[i].Tamano entonces   
            memoria[UP].IdProceso:= p[i].IdProceso 
            memoria[UP].TamanoOcupado= p[i].Tamano 
            memoria[UP].TamanoDisponible= memoria[i].TamanoTotal - memoria[i].TamanoOcupado
            memoria[UP].Estado= 'Ocupado'
            i:= i+1 
        Sino 
            UP= UP+1 
        FinSi
        Si memoria[1..4].estado = 'Ocupado' entonces  //si todos los espacios de memoria estan ocupados, salgo del bucle 
            band= VERDADERO 
        FinSi 
    FinMientras 
    Imprimir(Memoria) //Es un bucle nms que itera cada posicion del arreglo memoria
'''



from dataclasses import dataclass, field 
import csv 
import time
from enum import Enum 

#Definicion de estructuras 
@dataclass 

#Ambiente 
class StateProcess(Enum): 
    new= 'New'
    ready= 'Ready'
    suspended= 'Suspended'
    exec = 'Exec' #ejecutandose 
    finished = 'Finished'


class Process:
    def __init__(self, idprocess, arr_time, burst_time, size):
        self.idprocess = idprocess
        self.arr_time = arr_time
        self.burst_time = burst_time
        self.rem_time = burst_time   # tiempo restante
        self.waiting_time = 0
        self.idPart = None           # partición asignada
        self._state = StateProcess.new
        self.size = None 

    # Es para controlar estados que sean validos, como si solo pudiera tomar ciertos valores fijos, como si feura una constante 
    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value):
        if isinstance(value, StateProcess):
            self._state = value
        elif isinstance(value, str) and value in StateProcess._value2member_map_:
            self._state = StateProcess(value)
        else:
            raise ValueError(f"Estado inválido: {value}")
       
        print(f"[INFO] Proceso {self.idprocess} cambió a estado {self._state.value}") #Informar que cambio de estado 

class Partition: 
    def __init__(self, pid, size): #solamente lo que el objeto recibira como parametro
        self.pid  = pid  
        self.size =  int(size) 
        self.id_process = None 
        self.internal_frag= 0 
    

def load_process():                 #Instanciar objetos de procesos
    P1 = Process(1, arr_time=0, burst_time=20,size= 20)
    P2 = Process(2, arr_time=1, burst_time=15, size= 20)
    P3 = Process(3, arr_time=2, burst_time=10, size= 40)
    P4 = Process(4, arr_time=3, burst_time=12, size= 15)
    return [P1, P2, P3, P4]

def load_partitions(): 
    Part1= Partition(pid=1, size= 250)
    Part2= Partition(pid=2, size= 150)
    Part3= Partition(pid=3, size= 50)
    return [Part1, Part2, Part3]
#Proceso

#P= Partition(pid=1, size= 500)

Procesos= load_process()

for p in Procesos: 
    print('IdProceso: ', p.idprocess)
# print(Part1.__dict__ ,'/n', P1.__dict__, 
