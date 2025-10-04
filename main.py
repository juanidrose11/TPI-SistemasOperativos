import interfaz_grafica #importa el modulo interfaz.py
import memoria # importa el modulo particiones.py

#INICIO#
memoria.cargar_particiones() #crea las particiones
interfaz_grafica.iniciar_interfaz(memoria.Particiones) #inicia la interfaz grafica

#----------Ambiente----------

estadosdisponibles= ['Nuevo', 'Listo', 'Ejecucion', 'Bloqueado', 'Terminado']
class Entidad:
    def mostrar_atributos(self):
        for atributo, valor in self.__dict__.items(): 
            print(f"{atributo}: {valor}")

@dataclass 
class Proceso(Entidad):
    def __init__(self, idproceso, tiempo_arr, tiempo_irr, tamano, estado):
        self.idproceso = idproceso
        self.tiempo_arr = tiempo_arr   # tiempo de arrivo
        self.tiempo_irr = tiempo_irr   # tiempo de irrupcion
        self.tiempo_res = tiempo_irr   # tiempo restante
        self.tiempo_espera = 0   # tiempo de espera
        self.idPart = None           # partición asignada     # estado del proceso
        self.tamano = tamano 
      
        if estado in estadosdisponibles:
            self.estado = estado
        else:
            print(f"Estado inválido: {estado}. Se asigna None. al proceso {self.idproceso}")
            self.estado = None

    # Es para controlar estados que sean validos, como si solo pudiera tomar ciertos valores fijos, como si feura una constante 
class Particion(Entidad): 
    def __init__(self, par_id, tamano): #solamente lo que el objeto recibira como parametro
        self.par_id  = par_id  
        self.tamano =  int(tamano) 
        self.id_proceso = None 
        self.state= 'Libre' 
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
        tamano= int(filasProcesos[i][3])
        proceso= Proceso(idproceso, tiempo_arr, tiempo_irr, tamano, estado='Nuevo')
        listaProcesos.append(proceso)
    return list(listaProcesos)

def cargar_particiones(): 
    memoria=[]
    P0= Particion('SO', 100)
    P1= Particion('P1', 150)
    P2= Particion('P2', 150)    
    P3 = Particion('P3', 50)
    memoria.append(P0)
    memoria.append(P1)
    memoria.append(P2)
    memoria.append(P3)
    return list(memoria) 

def mostrar_procesos(procesos):
    for p in procesos: 
        p.mostrar_atributos()
        print(f'\n')
    #for i in range(len(procesos))
        #print(procesos[i].idproceso, procesos[i].tiempo_arr, procesos[i].tiempo_irr, procesos[i].tamano, procesos[i].estado)

def mostrar_particiones(particiones):
    for part in particiones: 
        part.mostrar_atributos() 
        print(f'\n')


    #for i in range(len(particiones)):
    #    print(particiones[i].par_id, particiones[i].tamano, particiones[i].state)