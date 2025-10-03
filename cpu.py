#------------------Simulacion--------------------
def simulador(proc_nuevos, Particiones):
    #CPU
    cpu= None #Proceso actualmente en CPU
    tiempoS = 0 #Tiempo de simulacion
    #mult_prog= 5 
    cola_listos= []
    cola_terminados= []
    proc_cargado=None
    while len(cola_terminados) < len(list(proc_nuevos)): 
        print(f"\n--- Tiempo de simulacion: {tiempoS} ---") 
        #Revisar si hay procesos que llegan en este tiempo de simulacion 

    for i in range(len(proc_nuevos)) : 
            #best fit 
            resg_fi= 0
            mejorParticion= None 
            for b in range(len(Particiones)):
                if Particiones[b].estado == 'Libre' and Particiones[b].tamaño == proc_nuevos[i].tamaño:  # si son del mismo tamaño, asigno FI = 0
                    Particiones[b].id_proceso = proc_nuevos[i].idproceso 
                    Particiones[b].state = 'Ocupado' 
                    proc_nuevos[i].state = 'Listo'
                    proc_nuevos[i].idPart = Particiones[b].par_id  
                    print(f'\n Se ha cargado el proceso {proc_nuevos[i].idproceso} en la particion {proc_nuevos[i].idPart}')
                    break 
                else: # Sino resguardo la FI 
                    if Particiones[b].state == 'Libre' and Particiones[b].tamaño> proc_nuevos[i].tamaño: 
                        resg_fi= Particiones[b].tamaño - proc_nuevos[i].tamaño 
                        mejorParticion= b 

            if mejorParticion is not None: 
                Particiones[mejorParticion].id_proceso= proc_nuevos[i].idproceso 
                Particiones[mejorParticion].frag_int= resg_fi
                Particiones[mejorParticion].estado = 'Ocupado'
                proc_nuevos[i].estado = 'Listo' 
                proc_nuevos[i].idPart = Particiones[mejorParticion].par_id 
                print(f'\n Se ha cargado el proceso {proc_nuevos[i].idproceso} en la particion {proc_nuevos[i].idPart}')

            if sum(1 for p in Particiones if p.estado == 'Ocupado') == 4:    
                break
    proc_cargado = proc_nuevos[i]
    return proc_cargado
            