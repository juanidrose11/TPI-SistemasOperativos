#modulo de simulador
import procesos 
import memoria

#variables globales
cpu_actual = None #proceso en la cpu
cola_terminados = [] #procesos terminados
tiempo_simulacion = 0 #tiempo
indice_procesos = 0 #indice para manejar procesos nuevos
referencia_ventana = None #referencia a la ventana principal
pausa = True #para pausar y despausar la simulacion
id_siguiente_paso = None #referencia del siguiente paso luego de pausar

#procesador SRTF    
def asignar_cpu(cola_listos, cpu_actual):
    if cola_listos:
        cpu_actual = cola_listos[0] #se asigna el proceso al procesador
        cpu_actual.estado = "Ejecucion" #cambia su estado
        cola_listos.remove(cola_listos[0]) #saca el proceso de la cola de listos
        print(f'\nSe cambió el estado del proceso {cpu_actual.idproceso} a Ejecucion')
    return cpu_actual
    
#simulador para la cpu
def simulador(ventana, func_actualizar_cpu, func_actualizar_particiones, func_actualizar_procesos, func_actualizar_estadisticas):
    #variables
    global cpu_actual, cola_terminados, tiempo_simulacion, indice_procesos, referencia_ventana
    global func_cpu, func_particiones, func_procesos, func_estadisticas
    global pausa
    #referencias para la interfaz
    referencia_ventana = ventana
    func_cpu = func_actualizar_cpu
    func_particiones = func_actualizar_particiones
    func_procesos = func_actualizar_procesos
    func_estadisticas = func_actualizar_estadisticas
    #resetear el estado para la simulacion
    cpu_actual = None
    cola_terminados.clear()
    tiempo_simulacion = 0
    indice_procesos = 0
    pausa = False 
    #llamar al primer paso de la simulacion
    paso_simulador()
    
def paso_simulador():
    global cpu_actual, cola_terminados, tiempo_simulacion, indice_procesos, referencia_ventana
    global pausa, id_siguiente_paso
    
    if pausa:
        id_siguiente_paso = None
        return
    
    #------------------Simulacion--------------------#
    #condicion de fin, si todos los procesos terminaron
    if len(cola_terminados) == len(procesos.listaProcesos):
        print("Carga de trabajo terminada. Procesos ejecutados: \n", len(cola_terminados))
        print("\nTiempo total de la simulacion: ",tiempo_simulacion,"segundos" )
        #actualizar la interfaz
        func_particiones(memoria.Particiones)
        func_procesos(procesos.listaProcesos)
        pausa = True #detener simulacion
        return
    
    #tiempo de la simulacion
    print ("Tiempo de simulacion actual: ", tiempo_simulacion," segundos")
    
    #memoria, cargar los procesos nuevos en la memoria
    for proceso in procesos.listaProcesos:
        if proceso.estado == 'Nuevo' and proceso.tiempoArribo <= tiempo_simulacion:
            memoria.best_fit(proceso)
            if memoria.proceso_cargado or memoria.proceso_suspendido:
                #actualizar la interfaz
                func_particiones(memoria.Particiones)
                func_procesos(procesos.listaProcesos)
        
    #memoria, para procesos suspendidos
    if memoria.cola_suspendidos:
        for proceso_suspendido in memoria.cola_suspendidos:
            print("Llamada de best fit en suspendidos")
            memoria.best_fit(proceso_suspendido)
            if memoria.proceso_cargado:
                #actualizar la interfaz
                func_particiones(memoria.Particiones)
                func_procesos(procesos.listaProcesos)
            
    #CPU
    if memoria.cola_listos and memoria.cola_listos[0].tiempoArribo <= tiempo_simulacion:
        #SRTF
        if cpu_actual is None: #ningun proceso en cpu
            print ("Procesos listos: ",len(memoria.cola_listos))
            cpu_actual = asignar_cpu(memoria.cola_listos, cpu_actual) #asigna el proceso a la cpu
            print ("Procesos listos: ",len(memoria.cola_listos))
            #actualizar la interfaz
            func_particiones(memoria.Particiones)
            func_procesos(procesos.listaProcesos)
        elif memoria.cola_listos[0].tiempoIrrupcion < cpu_actual.tiempo_res: #expropiacion
            cpu_actual.estado = 'Listo' #proceso expropiado a listo
            print(f'Se actualizo el estado del proceso {cpu_actual.idproceso}: "{cpu_actual.estado}')
            proceso_expropiado = cpu_actual
            cpu_actual = asignar_cpu(memoria.cola_listos, cpu_actual) #proceso nuevo a la cpu
            print("El proceso ",cpu_actual.idproceso, " expropió al proceso ", proceso_expropiado.idproceso, " de la cpu")
            memoria.cola_listos.insert(0,proceso_expropiado) #agrega el expropiado a listos en primera posicion
            #actualizar la interfaz
            func_particiones(memoria.Particiones)
            func_procesos(procesos.listaProcesos)
    
    #manejo del tiempo y terminacion de procesos
    if cpu_actual is not None: #si no hay ningun proceso en la cpu
        if cpu_actual.tiempo_res <= 0:
            cpu_actual.estado = 'Terminado'
            cola_terminados.append(cpu_actual)
            print ("Terminados: \n", len(cola_terminados))
            memoria.liberar_particion(cpu_actual.idproceso)
            print(f'Se actualizo el estado de {cpu_actual.idproceso} a {cpu_actual.estado}')
            cpu_actual = None
            #actualizar la interfaz
            func_particiones(memoria.Particiones)
            func_procesos(procesos.listaProcesos)
        else: 
            cpu_actual.tiempo_res -= 1
    #tiempo
    tiempo_simulacion += 1
    #actualizar la interfaz
    func_cpu(cpu_actual)
    func_estadisticas(tiempo_simulacion,
                      sum(1 for p in memoria.Particiones if p.estado == 'Ocupado'),
                      sum(1 for p in memoria.Particiones if p.estado == 'Libre'),
                      len(procesos.listaProcesos),
                      len(memoria.cola_listos),
                      len(memoria.cola_suspendidos),
                      len(cola_terminados))
    
    #siguiente paso de la simulacion, avanza a la siguiente unidad de tiempo
    if len(cola_terminados) <= len(procesos.listaProcesos):
        id_siguiente_paso = referencia_ventana.after(1000, paso_simulador) #1000 es el delay en milisegundos

#funcion de pausa
def pausar():
    global pausa
    pausa = True
    print("Simulacion pausada")

#funcion para reanudar
def reanudar():
    global pausa
    if pausa:
        pausa = False
        print("Simulacion reanudada")
        paso_simulador()
        
#funcion reiniciar ESTA NO ANDA TODAVIA
def reiniciar(ventana):
    global cpu_actual, cola_terminados, tiempo_simulacion, indice_procesos, pausa, id_siguiente_paso
    
    #detener cualquier paso programado
    if id_siguiente_paso is not None:
        ventana.after_cancel(id_siguiente_paso)
        id_siguiente_paso = None
        
    #resetear variables
    cpu_actual = None
    cola_terminados.clear()
    tiempo_simulacion = 0
    indice_procesos = 0
    pausa = True
    
    #resetear listas
    procesos.resetear_procesos()
    memoria.resetear_memoria()
    
    #actualizar la interfaz al estado inicial
    func_cpu(None)
    func_particiones(memoria.Particiones)
    #func_procesos(procesos.listaProcesos)
    #func_estadisticas(0,
                      #len(memoria.Particiones),
                      #len(memoria.Particiones),
                      #0,
                      #0,
                      #0)
    
    print("Simulacion reiniciada")        