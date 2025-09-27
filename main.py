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

#hola

from dataclasses import dataclass, field #libreria para trabajar con clases
import csv #libreria para leer archivos de .csv
import time 
from enum import Enum 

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
        self._state = Estado.new
        self.tamaño = None 

    # Es para controlar estados que sean validos, como si solo pudiera tomar ciertos valores fijos, como si feura una constante 
    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value):
        if isinstance(value, Estado):
            self._state = value
        elif isinstance(value, str) and value in Estado._value2member_map_:
            self._state = Estado(value)
        else:
            raise ValueError(f"Estado inválido: {value}")
       
        print(f"[INFO] Proceso {self.idproceso} cambió a estado {self._state.value}") #Informar que cambio de estado 

class Particion: 
    def __init__(self, par_id, tamaño): #solamente lo que el objeto recibira como parametro
        self.par_id  = par_id  
        self.tamaño =  int(tamaño) 
        self.id_proceso = None 
        self.frag_int= 0 #fragmentacion interna
    

def cargar_procesos():                 #Instanciar objetos de procesos
    P1 = Proceso(1, tiempo_arr=0, tiempo_irr=20, tamaño= 20)
    P2 = Proceso(2, tiempo_arr=1, tiempo_irr=15, tamaño= 20)
    P3 = Proceso(3, tiempo_arr=2, tiempo_irr=10, tamaño= 40)
    P4 = Proceso(4, tiempo_arr=3, tiempo_irr=12, tamaño= 15)
    return [P1, P2, P3, P4]

def cargar_particiones(): 
    Part1= Particion(par_id=1, tamaño= 250)
    Part2= Particion(par_id=2, tamaño= 150)
    Part3= Particion(par_id=3, tamaño= 50)
    return [Part1, Part2, Part3]
#Proceso
#P= Particion(par_id=1, tamaño= 500)

Procesos= cargar_procesos()

for p in Procesos: 
    print('IdProceso: ', p.id_proceso)
# print(Part1.__dict__ ,'/n', P1.__dict__, 
