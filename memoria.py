from entidad import Entidad 

Particiones = [] #lista de particiones
cola_listos = []
cola_suspendidos = []
#clase para las particiones
class Particion(Entidad): 
    def __init__(self, par_id, dir_comienzo, tamaño, estado, id_proceso): #solamente lo que el objeto recibira como parametro
        self.par_id  = par_id  
        self.dir_comienzo = dir_comienzo
        self.tamaño =  int(tamaño) 
        self.id_proceso = id_proceso 
        self.frag_int= 0 #fragmentacion interna
        self.estado = estado #estado de la particion, si esta libre o ocupada

#funcion para crear y cargar las particiones
def cargar_particiones():
    memoria=[]
    P0= Particion('P0', 0, 100, 'Ocupado','SO')
    P1= Particion('P1', 100, 250, 'Libre',None)
    P2= Particion('P2', 350, 150, 'Libre',None)    
    P3 = Particion('P3', 400, 50, 'Libre',None)
    memoria.append(P0)
    memoria.append(P1)
    memoria.append(P2)
    memoria.append(P3)
    #Informacion de seteo 
    print("Se han seteado las particiones")
    for fila in memoria: 
        fila.mostrar_atributos() 

    global Particiones #esto es para usar la variable global
    Particiones = memoria

#funcion para resetear las particiones de procesos terminados    
def liberar_particion(idproceso):
    for par in Particiones:
        if par.id_proceso == idproceso:
            par.id_proceso = None
            par.frag_int = 0
            par.estado = 'Libre'
            print("Se liberó la particion: ",par.par_id)
            
#funcion para resetear la memoria
def resetear_memoria():
    global cola_suspendidos, cola_listos, Particiones
    cola_listos = []
    cola_suspendidos = []
    Particiones = []
    cargar_particiones()

#funcion para asignar procesos a las particiones de la memoria
def best_fit(proc_nuevo):
    global Particiones
    global cola_listos
    #algoritmo best fit - memoria
    resg_fi = float('inf')
    mejorParticion = None 
    proceso_cargado = False
    for part in Particiones:
        if sum(1 for p in Particiones if p.estado == 'Ocupado') == 4:
            break 
        if part.estado != 'Libre':
            continue

        if part.tamaño == proc_nuevo.tamaño: 
            part.id_proceso = proc_nuevo.idproceso 
            part.estado = 'Ocupado' 
            proc_nuevo.idPart = part.par_id 
            proc_nuevo.estado = 'Listo'
            cola_listos.append(proc_nuevo) #añade el proceso a la cola de listos
            print(f'\n Se cargó el proceso {proc_nuevo.idproceso} en la partición {proc_nuevo.idPart}')
            print(f'\n Se cambió el estado del proceso {proc_nuevo.idproceso} a Listo')
            mejorParticion = None
            proceso_cargado = True
            break  # solo rompe el bucle de particiones
        else: 
            if (part.tamaño > proc_nuevo.tamaño) and ((part.tamaño - proc_nuevo.tamaño) < resg_fi): 
                resg_fi = part.tamaño - proc_nuevo.tamaño 
                mejorParticion = part 

    if mejorParticion is not None: 
        mejorParticion.id_proceso = proc_nuevo.idproceso
        mejorParticion.frag_int = resg_fi 
        mejorParticion.estado = 'Ocupado'
        proc_nuevo.estado = 'Listo'
        proc_nuevo.idPart = mejorParticion.par_id
        cola_listos.append(proc_nuevo) #añade el proceso a la cola de listos
        print(f'\n Se cargó el proceso {proc_nuevo.idproceso} en la partición {proc_nuevo.idPart}')
        print(f'\n Se cambió el estado del proceso {proc_nuevo.idproceso} a Listo')
        proceso_cargado = True
    
    if proceso_cargado and proc_nuevo in cola_suspendidos:
        cola_suspendidos.remove(cola_suspendidos[0])
        
    if not proceso_cargado:
        if not proc_nuevo in cola_suspendidos:
            proc_nuevo.estado = 'Suspendido'
            cola_suspendidos.append(proc_nuevo)
        
          
        