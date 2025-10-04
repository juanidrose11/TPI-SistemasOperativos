#modulo de simulador

#simulador
def simulador(proc_nuevos,Particiones):
    cpu= None #Proceso actualmente en CPU
    tiempoS = 0 #Tiempo de simulacion
    mult_prog= 5 
    cola_listos= []
    cola_terminados= []
    #------------------Simulacion--------------------
    #while len(cola_terminados) < len(proc_nuevos):  # lo corto por ahora solo armamos la logica del best fit pro ahora
        #print(f"\n--- Tiempo de simulacion: {tiempoS} ---") 
        #Revisar si hay procesos que llegan en este tiempo de simulacion 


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
        
    #procesador SRTF
    def asignar_cpu(cola_listos,cpu_actual):
        cpu_actual = cola_listos[0] #se asigna el proceso al procesador
        cpu_actual.estado = "Ejecucion" #cambia su estado
        return cpu_actual
    print(cola_listos)
    if cola_listos:#se fija si hay procesos en la lista
        if cpu is None:#cpu sin ningun proceso
            cpu = asignar_cpu(cola_listos,cpu)
        elif cola_listos[0].tiempoIrrupcion < cpu.tiempo_res :#si ya hay un proceso en cpu
            cpu = asignar_cpu(cola_listos,cpu)
        print(f'\n Se cambió el estado del proceso {proc.idproceso} a Ejecucion')      
    
    return cpu