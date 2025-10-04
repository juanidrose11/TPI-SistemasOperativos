from dataclasses import dataclass #libreria para trabajar con clases

Particiones = [] #lista de particiones

#Definicion de estructuras 
@dataclass

#clase para las particiones
class Particion: 
    def __init__(self, par_id, tamaño,estado,id_proceso): #solamente lo que el objeto recibira como parametro
        self.par_id  = par_id  
        self.tamaño =  int(tamaño) 
        self.id_proceso = id_proceso 
        self.frag_int= 0 #fragmentacion interna
        self.estado = estado #estado de la particion, si esta libre o ocupada
    def __str__(self):
        return f"ID: {self.par_id} | Tamaño: {self.tamaño}K | Estado: {self.estado} | Proceso: {self.id_proceso} | Fragmentacion: {self.frag_int}"    
    
def cargar_particiones():
    memoria=[]
    P0= Particion('P0', 100, 'Ocupado','SO')
    P1= Particion('P1', 250, 'Libre',None)
    P2= Particion('P2', 150, 'Libre',None)    
    P3 = Particion('P3', 50, 'Libre',None)
    memoria.append(P0)
    memoria.append(P1)
    memoria.append(P2)
    memoria.append(P3)
    global Particiones 
    Particiones = memoria

#funcion para asignar procesos a las particiones de la memoria
def best_fit(proc_nuevos, Particiones):
    cola_listos= []
    #algoritmo best fit - memoria
    for proc in proc_nuevos: 
        resg_fi = float('inf')
        mejorParticion = None 

        for part in Particiones:  
            if part.estado != 'Libre':
                continue

            if part.tamaño == proc.tamaño: 
                part.id_proceso = proc.idproceso 
                part.estado = 'Ocupado' 
                proc.idPart = part.par_id 
                proc.estado = 'Listo'
                cola_listos.append(proc) #añade el proceso a la cola de listos
                print(f'\n Se cargó el proceso {proc.idproceso} en la partición {proc.idPart}')
                print(f'\n Se cambió el estado del proceso {proc.idproceso} a Listo')
                mejorParticion = None 
                break  # solo rompe el bucle de particiones, no el de procesos
            else: 
                if (part.tamaño > proc.tamaño) and ((part.tamaño - proc.tamaño) < resg_fi): 
                    resg_fi = part.tamaño - proc.tamaño 
                    mejorParticion = part 

        if mejorParticion is not None: 
            mejorParticion.id_proceso = proc.idproceso
            mejorParticion.frag_int = resg_fi 
            mejorParticion.estado = 'Ocupado'
            proc.estado = 'Listo'
            proc.idPart = mejorParticion.par_id
            cola_listos.append(proc) #añade el proceso a la cola de listos
            print(f'\n Se cargó el proceso {proc.idproceso} en la partición {proc.idPart}')
            print(f'\n Se cambió el estado del proceso {proc.idproceso} a Listo')
            
        if sum(1 for p in Particiones if p.estado == 'Ocupado') == 4:
            break #para salir del bucle si ya estan ocupadas todas las particiones
    return cola_listos
