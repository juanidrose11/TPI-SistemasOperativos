#modulo de simulador

#simulador para la cpu
def simulador(cola_listos):
    cpu= None #Proceso actualmente en CPU
    tiempoS = 0 #Tiempo de simulacion
    mult_prog= 5 
    cola_terminados= []
    #------------------Simulacion--------------------
    #while len(cola_terminados) < len(proc_nuevos):  # lo corto por ahora solo armamos la logica del best fit pro ahora
        #print(f"\n--- Tiempo de simulacion: {tiempoS} ---") 
        #Revisar si hay procesos que llegan en este tiempo de simulacion 
        
    #procesador SRTF
    def asignar_cpu(cola_listos,cpu_actual):
        if cola_listos:
            cpu_actual = cola_listos[0] #se asigna el proceso al procesador
            cpu_actual.estado = "Ejecucion" #cambia su estado
            cola_listos.remove(cola_listos[0]) #saca el proceso de la cola de listos
            print(f'\n Se cambió el estado del proceso {cola_listos[0].idproceso} a Ejecucion')  
        return cpu_actual
    
    print("Antes: ",cola_listos)
    if cola_listos:#se fija si hay procesos en la lista
        if cpu is None:#cpu sin ningun proceso
            cpu = asignar_cpu(cola_listos,cpu)
        elif cola_listos[0].tiempoIrrupcion < cpu.tiempo_res :#si ya hay un proceso en cpu
            cpu = asignar_cpu(cola_listos,cpu)     
    print("Despues: ",cola_listos)
    
    return cpu