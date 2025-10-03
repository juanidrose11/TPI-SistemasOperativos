#modulo para manejo de cpu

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


    #algoritmo best fit - funca 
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
                proc.estado = 'Ejecucion'
                print(f'\n Se cargó el proceso {proc.idproceso} en la partición {proc.idPart}')
                print(f'\n Se cambió el estado del proceso {proc.idproceso} a Ejecucion') 
                break  # solo rompe el bucle de particiones, no el de procesos

            else: 
                if (part.tamaño > proc.tamaño) and ((part.tamaño - proc.tamaño) < resg_fi): 
                    resg_fi = part.tamaño - proc.tamaño 
                    mejorParticion = part 

        if mejorParticion is not None: 
            mejorParticion.id_proceso = proc.idproceso
            mejorParticion.frag_int = resg_fi 
            mejorParticion.estado = 'Ocupado'
            proc.estado = 'Ejecucion'
            proc.idPart = mejorParticion.par_id
            print(f'\n Se cargó el proceso {proc.idproceso} en la partición {proc.idPart}')
            print(f'\n Se cambió el estado del proceso {proc.idproceso} a Ejecucion') 
            cpu = proc
        if sum(1 for p in Particiones if p.estado == 'Ocupado') == 4:
            break
    return cpu

    #print('Procesos actualizados')
    #mostrar_procesos(proc_nuevos)

    #print('Particiones actualizadas')
    #mostrar_particiones(Particiones)

    ''' for i in range(len(proc_nuevos)) : 

            #best fit 
            resg_fi= 0
            mejorParticion= None 
            for b in range(len(Particiones)):
                if Particiones[b].state == 'Libre' and Particiones[b].tamano == proc_nuevos[i].tamano:  # si son del mismo tamano, asigno FI = 0
                    Particiones[b].id_proceso = proc_nuevos[i].idproceso 
                    Particiones[b].state = 'Ocupado' 
                    proc_nuevos[i].state = 'Listo'
                    proc_nuevos[i].idPart = Particiones[b].par_id  
                    print(f'\n Se ha cargado el proceso {proc_nuevos[i].idproceso} en la particion {proc_nuevos[i].idPart}')
                    break 
                else: # Sino resguardo la FI 
                    if Particiones[b].state == 'Libre' and Particiones[b].tamano> proc_nuevos[i].tamano: 
                        resg_fi= Particiones[b].tamano - proc_nuevos[i].tamano 
                        mejorParticion= b 

            if mejorParticion is not None: 
                Particiones[mejorParticion].id_proceso= proc_nuevos[i].idproceso 
                Particiones[mejorParticion].frag_interna= resg_fi
                Particiones[mejorParticion].state = 'Ocupado'
                proc_nuevos[i].state = 'Listo' 
                proc_nuevos[i].idPart = Particiones[mejorParticion].par_id 
                print(f'\n Se ha cargado el proceso {proc_nuevos[i].idproceso} en la particion {proc_nuevos[i].idPart}')

            if sum(1 for p in Particiones if p.state == 'Ocupado') == 4:
                break
    '''
                #Funca pero nose que toque y ahora se rompio, despues lo arreglo  y veo si lo puedo hacer mas limpio el codigo 
                