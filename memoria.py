from entidad import Entidad

Particiones = [] #lista de particiones
cola_listos = [] #lista de procesos en estado de listo
cola_suspendidos = [] #lista de procesos en estado de suspendido
procesos_grandes = [] #lista para procesos que no entran
proceso_cargado = False
proceso_suspendido = False
prints_memoria = []
procesos_en_cpu = 0 #con esta variable controlo si hay un proceso en la cpu para la multiprogramcaion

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
    global Particiones
    P0= Particion('P0', 0, 100, 'Ocupado','SO') #particion para el sistema operativo
    P1= Particion('P1', 100, 250, 'Libre',None)
    P2= Particion('P2', 350, 150, 'Libre',None)    
    P3 = Particion('P3', 400, 50, 'Libre',None)
    #agregar particiones a la lista
    Particiones.append(P0)
    Particiones.append(P1)
    Particiones.append(P2)
    Particiones.append(P3)

#funcion para resetear las particiones de procesos terminados    
def liberar_particion(idproceso):
    for par in Particiones:
        if par.id_proceso == idproceso:
            par.id_proceso = None
            par.frag_int = 0
            par.estado = 'Libre'
            prints_memoria.append(f'Se liberó la particion {par.par_id}')
            
#funcion para resetear la memoria
def resetear_memoria():
    global procesos_en_cpu,prints_memoria, cola_suspendidos, cola_listos, Particiones,proceso_cargado,proceso_suspendido,procesos_grandes
    cola_listos.clear()
    cola_suspendidos.clear()
    Particiones.clear()
    procesos_grandes.clear()
    proceso_cargado = False
    proceso_suspendido = False
    prints_memoria.clear()
    procesos_en_cpu = 0
    cargar_particiones()

#funcion para asignar procesos a las particiones de la memoria
def best_fit(proc_nuevo):
    #variables globales
    global Particiones,cola_listos, proceso_cargado, proceso_suspendido, procesos_grandes
    #algoritmo best fit - memoria
    resg_fi = float('inf')
    mejorParticion = None 
    proceso_cargado = False
    proceso_suspendido = False
    multiprogramacion_alcanzada = False
    #controlar si el proceso es demasiado grande
    if proc_nuevo.tamaño > 250:
        global procesos_grandes
        prints_memoria.append(f'El proceso {proc_nuevo.idproceso} supera el tamaño de la particion mas grande')
        procesos_grandes.append(proc_nuevo)
        return
    #controlar multiprogramacion 5
    if (len(cola_listos) + len(cola_suspendidos)) + procesos_en_cpu >= 5:
        multiprogramacion_alcanzada = True
        if sum(1 for p in Particiones if p.estado == 'Ocupado') == 4:
            return
    #bucle best fit
    for part in Particiones:
        #todas las particiones ocupdas
        if sum(1 for p in Particiones if p.estado == 'Ocupado') == 4:
            break
        #particiones libres
        if part.estado != 'Libre':
            continue # va a la siguiente particion
        if part.tamaño == proc_nuevo.tamaño: 
            part.id_proceso = proc_nuevo.idproceso 
            part.estado = 'Ocupado' 
            proc_nuevo.idPart = part.par_id 
            proc_nuevo.estado = 'Listo'
            cola_listos.append(proc_nuevo) #añade el proceso a la cola de listos
            prints_memoria.append(f'Se cargó el proceso {proc_nuevo.idproceso} en la partición {proc_nuevo.idPart}')
            prints_memoria.append(f' Se cambió el estado del proceso {proc_nuevo.idproceso} a Listo')
            mejorParticion = None
            proceso_cargado = True
            break  # solo rompe el bucle de particiones
        else: 
            if (part.tamaño > proc_nuevo.tamaño) and ((part.tamaño - proc_nuevo.tamaño) < resg_fi): 
                resg_fi = part.tamaño - proc_nuevo.tamaño 
                mejorParticion = part 
    #best fit
    if mejorParticion is not None: 
        mejorParticion.id_proceso = proc_nuevo.idproceso
        mejorParticion.frag_int = resg_fi 
        mejorParticion.estado = 'Ocupado'
        proc_nuevo.estado = 'Listo'
        proc_nuevo.idPart = mejorParticion.par_id
        cola_listos.append(proc_nuevo) #añade el proceso a la cola de listos
        prints_memoria.append(f' Se cargó el proceso {proc_nuevo.idproceso} en la partición {proc_nuevo.idPart}')
        prints_memoria.append(f' Se cambió el estado del proceso {proc_nuevo.idproceso} a Listo')
        proceso_cargado = True
    #sacar de suspendido al proceso cargado
    if proceso_cargado and (proc_nuevo in cola_suspendidos):
        prints_memoria.append(f'Se cargó el proceso suspendido {proc_nuevo.idproceso} a la memoria')
        cola_suspendidos.remove(proc_nuevo)
   
    #agregar proceso no cargado a suspendido
    if not proceso_cargado and not multiprogramacion_alcanzada:
        if not (proc_nuevo in cola_suspendidos):
            proceso_suspendido = True
            proc_nuevo.estado = 'Suspendido'
            prints_memoria.append(f'El proceso {proc_nuevo.idproceso} pasó a {proc_nuevo.estado}')
            cola_suspendidos.append(proc_nuevo)

    #ordenar listas
    cola_listos.sort(key=lambda proceso: proceso.tiempo_res)
    cola_suspendidos.sort(key=lambda proceso: proceso.tiempo_res,reverse=True) #ordenar
