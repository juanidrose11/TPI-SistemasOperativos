#modulo de simulador
import procesos 
import memoria

#variables globales
cpu_actual = None #proceso en la cpu
cola_terminados = [] #procesos terminados
tiempo_simulacion = 0 #tiempo
referencia_ventana = None #referencia a la ventana principal
pausa = True #para pausar y despausar la simulacion
id_siguiente_paso = None #referencia del siguiente paso luego de pausar
prints = []
estadisticas_finales = []

#procesador SRTF    
def asignar_cpu(cola_listos, cpu_actual):
    if cola_listos:
        #buscar el proceso con menor tiempo restante
        proceso_menor = min(cola_listos, key=lambda p: p.tiempo_res)
        #asignarlo a la CPU
        cpu_actual = proceso_menor
        cpu_actual.estado = "Ejecucion"
        #quitarlo de la cola de listos
        cola_listos.remove(proceso_menor)
        prints.append(f'Se cambió el estado del proceso {cpu_actual.idproceso} a Ejecucion')
    return cpu_actual
    
#simulador para la cpu
def simulador(ventana, func_actualizar_cpu, func_actualizar_particiones, func_actualizar_procesos, func_actualizar_estadisticas,func_actualizar_estadisticas_finales):
    #variables
    global cpu_actual, cola_terminados, tiempo_simulacion, referencia_ventana
    global func_cpu, func_particiones, func_procesos, func_estadisticas, func_estadisticas_finales
    global pausa
    #referencias para la interfaz
    referencia_ventana = ventana
    func_cpu = func_actualizar_cpu
    func_particiones = func_actualizar_particiones
    func_procesos = func_actualizar_procesos
    func_estadisticas = func_actualizar_estadisticas
    func_estadisticas_finales = func_actualizar_estadisticas_finales
    #resetear el estado para la simulacion
    cpu_actual = None
    cola_terminados.clear()
    tiempo_simulacion = 0
    pausa = False 
    #llamar al primer paso de la simulacion
    paso_simulador()
    
def paso_simulador():
    global cpu_actual, cola_terminados, tiempo_simulacion, referencia_ventana
    global pausa, id_siguiente_paso, lista
    tiempo_espera = 0
    tiempo_retorno = 0
    if pausa:
        id_siguiente_paso = None
        return
    
    #------------------Simulacion--------------------#
    #1-CPU
    #manejo del tiempo y terminacion de procesos
    if cpu_actual is not None: #si no hay ningun proceso en la cpu
        cpu_actual.tiempo_res -= 1

        # si termina en ESTE instante
        if cpu_actual.tiempo_res == 0:
            prints.append(f'EL PROCESO {cpu_actual.idproceso} TERMINO EN {tiempo_simulacion}')
            cpu_actual.estado = 'Terminado'
            cpu_actual.tiempo_retorno = (tiempo_simulacion + 1) - cpu_actual.tiempoArribo
            cola_terminados.append(cpu_actual)
            memoria.liberar_particion(cpu_actual.idproceso)
            prints.append(f'Se actualizo el estado de {cpu_actual.idproceso} a Terminado')
            prints.append(f'Procesos terminados: {len(cola_terminados)}')
            cpu_actual = None
            memoria.procesos_en_cpu = 0
            #cargar a memoria en el mismo instante
            for proceso_suspendido in memoria.cola_suspendidos:
                memoria.best_fit(proceso_suspendido)
                if memoria.proceso_cargado: 
                    #actualizar la interfaz
                    prints.extend(memoria.prints_memoria)
                    func_particiones(memoria.Particiones)
                    func_procesos(procesos.listaProcesos)
                    break
            for proceso in procesos.listaProcesos:
                if proceso.estado == 'Nuevo' and proceso.tiempoArribo <= tiempo_simulacion:
                    memoria.best_fit(proceso)
                    if memoria.proceso_cargado or memoria.proceso_suspendido: 
                        #actualizar la interfaz
                        prints.extend(memoria.prints_memoria)
                        func_particiones(memoria.Particiones)
                        func_procesos(procesos.listaProcesos)
                        break
            #carga un proceso en el mismo instante
            if memoria.cola_listos:
                cpu_actual = asignar_cpu(memoria.cola_listos, cpu_actual)
                memoria.procesos_en_cpu = 1

    #condicion de fin, si todos los procesos terminaron
    if (len(cola_terminados) + len(memoria.procesos_grandes)) == len(procesos.listaProcesos):
        prints.append(f'Carga de trabajo terminada. Procesos ejecutados: {len(cola_terminados)}')
        prints.append(f'Tiempo total de la simulacion: {tiempo_simulacion} segundos')
        #Aviso de tiempo de espera y retorno promedio
        for proc in cola_terminados:
            proc.tiempo_espera = proc.tiempo_retorno - proc.tiempoIrrupcion
            tiempo_espera=tiempo_espera + proc.tiempo_espera
            tiempo_retorno=tiempo_retorno + proc.tiempo_retorno
            estadisticas_finales.append(
                f"Tiempos de {proc.idproceso} - Retorno: {proc.tiempo_retorno} segundos - Espera: {proc.tiempo_espera} segundos"
            )
        estadisticas_finales.append(f'Tiempo de retorno promedio: {round(tiempo_retorno/len(cola_terminados),2)} segundos')
        estadisticas_finales.append(f'Tiempo de espera promedio: {round(tiempo_espera/len(cola_terminados),2)} segundos')
        estadisticas_finales.append(f"Rendimiento del sistema (throughput): {round((len(cola_terminados)/tiempo_simulacion),4)} procesos por unidad de tiempo")
        
        if memoria.procesos_grandes:
            prints.append(f'Procesos que no se ejecutaron:')
            for proc in memoria.procesos_grandes:
                prints.append(f'|{proc.idproceso}| ')
        #actualizar la interfaz
        func_estadisticas_finales(estadisticas_finales)
        func_estadisticas(tiempo_simulacion,prints,len(memoria.cola_listos),len(memoria.cola_suspendidos))
        func_particiones(memoria.Particiones)
        func_procesos(procesos.listaProcesos)
        pausa = True #detener simulacion
        return

    #memoria, para procesos suspendidos
    if memoria.cola_suspendidos:
        for proceso_suspendido in memoria.cola_suspendidos:
            memoria.best_fit(proceso_suspendido)
            if memoria.proceso_cargado:
                #actualizar la interfaz
                prints.extend(memoria.prints_memoria)
                func_particiones(memoria.Particiones)
                func_procesos(procesos.listaProcesos)

    #memoria, cargar los procesos nuevos en la memoria
    for proceso in procesos.listaProcesos:
        if proceso.estado == 'Nuevo' and proceso.tiempoArribo <= tiempo_simulacion:
            if proceso not in memoria.procesos_grandes:
                memoria.best_fit(proceso)
            if memoria.proceso_cargado or memoria.proceso_suspendido:
                #actualizar la interfaz
                prints.extend(memoria.prints_memoria)
                func_particiones(memoria.Particiones)
                func_procesos(procesos.listaProcesos)
            
    #CPU
    if memoria.cola_listos and memoria.cola_listos[0].tiempoArribo <= tiempo_simulacion:
        #SRTF
        if cpu_actual is None: #ningun proceso en cpu
            cpu_actual = asignar_cpu(memoria.cola_listos, cpu_actual) #asigna el proceso a la cpu
            memoria.procesos_en_cpu = 1
            #actualizar la interfaz
            func_particiones(memoria.Particiones)
            func_procesos(procesos.listaProcesos)
        elif memoria.cola_listos[0].tiempo_res < cpu_actual.tiempo_res: #expropiacion
            cpu_actual.estado = 'Listo' #proceso expropiado a listo
            prints.append(f'Se actualizo el estado del proceso {cpu_actual.idproceso}: {cpu_actual.estado}')
            proceso_expropiado = cpu_actual
            cpu_actual = asignar_cpu(memoria.cola_listos, cpu_actual) #proceso nuevo a la cpu
            prints.append(f'El proceso {cpu_actual.idproceso} expropió al proceso {proceso_expropiado.idproceso} de la cpu')
            memoria.cola_listos.insert(0,proceso_expropiado) #agrega el expropiado a listos en primera posicion
            memoria.procesos_en_cpu = 1
            #actualizar la interfaz
            func_particiones(memoria.Particiones)
            func_procesos(procesos.listaProcesos)

    #actualizar la interfaz
    func_cpu(cpu_actual)
    func_estadisticas(tiempo_simulacion,prints,len(memoria.cola_listos),len(memoria.cola_suspendidos))
    #tiempo total de la simulacion
    tiempo_simulacion += 1
    
    #siguiente paso de la simulacion, avanza a la siguiente unidad de tiempo
    if len(cola_terminados) <= len(procesos.listaProcesos):
        id_siguiente_paso = referencia_ventana.after(10, paso_simulador) #1000 es el delay en milisegundos

'''#funcion de pausa
def pausar():
    global pausa
    pausa = True

#funcion para reanudar
def reanudar():
    global pausa
    if pausa:
        pausa = False
        paso_simulador()'''
        
#funcion reiniciar
def reiniciar(ventana):
    global id_siguiente_paso, estadisticas_finales, cpu_actual, cola_terminados, tiempo_simulacion, pausa, prints
    
    #detener cualquier paso programado
    if id_siguiente_paso is not None:
        ventana.after_cancel(id_siguiente_paso)
        id_siguiente_paso = None
        
    #resetear variables
    cpu_actual = None
    cola_terminados.clear()
    tiempo_simulacion = 0
    prints = []
    estadisticas_finales = []
    pausa = True
    
    #resetear listas
    procesos.resetear_procesos()
    memoria.resetear_memoria()
    
    #actualizar la interfaz al estado inicial
    func_cpu(None)
    func_particiones(memoria.Particiones)