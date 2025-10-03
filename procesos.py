#modulo para los procesos

#estados de los procesos
estadosdisponibles = ['Nuevo', 'Listo', 'Ejecucion', 'Suspendido', 'Terminado']

#clase para los procesos
 
class Proceso:
    def __init__(self, idproceso, tiempoArribo, tiempoIrrupcion, tamaño, estado):
        self.idproceso = idproceso
        self.tamaño = tamaño
        self.tiempoArribo = tiempoArribo   # tiempo de arrivo
        self.tiempoIrrupcion = tiempoIrrupcion   # tiempo de irrupcion
        self.tiempo_res = tiempoIrrupcion   # tiempo restante
        self.tiempo_espera = 0   # tiempo de espera
        self.idPart = None  # partición asignada     
        self.estado = None # estado del proceso
      
        if estado in estadosdisponibles:
            self.estado = estado
        else:
            print(f"Estado inválido: {estado}. Se asigna None. al proceso {self.idproceso}")
            self.estado = None

#funcioj para cargar procesos nuevos desde el archivo CSV
def cargar_procesos(filasProcesos):
    listaProcesos= [] 
    for i in range(1, len(filasProcesos)): #comenzar en 1 para evitar la fila de encabezado 
        idproceso = filasProcesos[i][0] #la i es la fila y el segundo numero es la columna
        tamaño = int(filasProcesos[i][1])
        tiempoArribo = int(filasProcesos[i][2])
        tiempoIrrupcion = int(filasProcesos[i][3])
        estado = 'Nuevo'
        proceso = Proceso(idproceso, tiempoArribo, tiempoIrrupcion, tamaño, estado) #pone los datos en un objeto de tipo proceso
        listaProcesos.append(proceso) # guarda cada objeto proceso en una lista
    for i in range(len(listaProcesos)):
        print(listaProcesos[i])
        print(listaProcesos[i].idproceso, listaProcesos[i].tiempoArribo, listaProcesos[i].tiempoIrrupcion, listaProcesos[i].tamaño, listaProcesos[i].estado)
    return listaProcesos
