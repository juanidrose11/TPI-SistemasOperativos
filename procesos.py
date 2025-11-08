#modulo para los procesos
from entidad import Entidad #importa la clase entidad

#estados de los procesos
estadosdisponibles = ['Nuevo', 'Listo', 'Ejecucion', 'Suspendido', 'Terminado']

listaProcesos = []
# lista pública para que la interfaz lea los eventos
eventos = []

def emitir_evento(msg, tiempo=None):
    """Añade msg a la lista de eventos. Si se proporciona tiempo, lo antepone."""
    if tiempo is not None:
        full = f"TS={tiempo} {msg}"
    else:
        full = str(msg)
    try:
        eventos.append(full)
    except Exception:
        pass

#clase para los procesos
 
class Proceso(Entidad):
    def __init__(self, idproceso, tiempoArribo, tiempoIrrupcion, tamaño, estado):
        self.idproceso = idproceso
        self.tamaño = tamaño
        self.tiempoArribo = tiempoArribo   # tiempo de arrivo
        self.tiempoIrrupcion = tiempoIrrupcion   # tiempo de irrupcion
        self.tiempo_res = tiempoIrrupcion   # tiempo restante
        self.tiempo_espera = 0   # tiempo de espera
        self.idPart = None  # partición asignada
      
        if estado in estadosdisponibles:
            self.estado = estado
        else:
            print(f"Estado inválido: {estado}. Se asigna 'Nuevo' al proceso {self.idproceso}")
            self.estado = "Nuevo"

#funcion para ordenar los procesos
def ordenar_procesos(listaProcesos):
    listaProcesos.sort(key=lambda proceso: (proceso.tiempoArribo, proceso.idproceso))
    
#funcion para resetear la lista de los procesos
def resetear_procesos():
    global listaProcesos
    listaProcesos = []

#funcioj para cargar procesos nuevos desde el archivo CSV
def cargar_procesos(filasProcesos):
    global listaProcesos
    for i in range(1, len(filasProcesos)): #comenzar en 1 para evitar la fila de encabezado 
        idproceso = filasProcesos[i][0] #la i es la fila y el segundo numero es la columna
        tamaño = int(filasProcesos[i][1])
        tiempoArribo = int(filasProcesos[i][2])
        tiempoIrrupcion = int(filasProcesos[i][3])
        estado = 'Nuevo'
        proceso = Proceso(idproceso, tiempoArribo, tiempoIrrupcion, tamaño, estado) #pone los datos en un objeto de tipo proceso
        listaProcesos.append(proceso) # guarda cada objeto proceso en una lista
    #para ordenar los procesos por tiempo de arrivo y su id
    ordenar_procesos(listaProcesos)
    
    #Informacion de lectura de csv
    emitir_evento('Se ha realizado la lectura de procesos.csv')

#    for i in range(len(listaProcesos)):
#        try:
#            listaProcesos[i].mostrar_atributos()
#        except Exception:
            # si mostrar_atributos no existe o falla, escribir evento simple
#            emitir_evento(f'Proceso cargado: {listaProcesos[i].idproceso}')
