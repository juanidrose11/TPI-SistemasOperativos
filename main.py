import interfaz_grafica #importa el modulo interfaz.py
import particiones as part #importa el modulo particiones.py

#INICIO#
interfaz_grafica.iniciar_interfaz() #inicia la interfaz grafica


#CPU
cpu= None #Proceso actualmente en CPU
tiempoS = 0 #Tiempo de simulacion
mult_prog= 5 
cola_listos= []
cola_terminados= []
#------------------Simulacion--------------------
while len(cola_terminados) < len(proc_nuevos): 
    print(f"\n--- Tiempo de simulacion: {tiempoS} ---") 
    #Revisar si hay procesos que llegan en este tiempo de simulacion 

'''    for i in range(len(proc_nuevos)) : 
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
''' #Funca pero nose que toque y ahora se rompio, despues lo arreglo  y veo si lo puedo hacer mas limpio el codigo 