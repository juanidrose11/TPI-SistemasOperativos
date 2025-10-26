#import interfaz_grafica #importa el modulo interfaz.py
import procesos 
import memoria # importa el modulo particiones.py
import procesos
import lector_csv
import time
import entidad


#procesador SRTF    
def asignar_cpu(cola_listos, cpu_actual):
    if cola_listos:
        cpu_actual = cola_listos[0] #se asigna el proceso al procesador
        cpu_actual.estado = "Ejecucion" #cambia su estado
        cola_listos.remove(cola_listos[0]) #saca el proceso de la cola de listos
        print(f'\n Se cambió el estado del proceso {cpu_actual.idproceso} a Ejecucion')
    return cpu_actual
    
#simulador para la cpu
def simulador():
    global tiempo_simulacion 
    #Proceso actualmente en CPU
    cpu= None
    cola_terminados= []
    #Asignacion de contadores 
    tiempo_simulacion = 0
    i=0
    #------------------Simulacion--------------------#
    while (len(cola_terminados) != (len(procesos.listaProcesos)-1)) :
        print ("Tiempo de simulacion actual: ", tiempo_simulacion," segundos")
        #memoria
        while i < len(procesos.listaProcesos) and tiempo_simulacion == procesos.listaProcesos[i].tiempoArribo:
            #asigna el proceso a una particion   
            memoria.best_fit(procesos.listaProcesos[i])
            i= i+1
        #cpu
        if memoria.cola_listos and memoria.cola_listos[0].tiempoArribo <= tiempo_simulacion:#se fija si hay procesos en la lista y que coincida el tiempo
            if cpu is None:#cpu sin ningun proceso
                cpu = asignar_cpu(memoria.cola_listos, cpu) #pone el nuevo proceso en la cpu  
            elif memoria.cola_listos[0].tiempoIrrupcion < cpu.tiempo_res :
                print(f'Se actualizo el estado del proceso {cpu.idproceso}: "{cpu.estado}" a Listo')
                cpu.estado = 'Listo' 
                
                proceso_expropiado = cpu # 1. Guarda P1 (el que está en CPU)
                
                # 2. Asigna P2 (el de la cola) a la CPU.
                #    (asignar_cpu saca P2 de la cola)
                cpu = asignar_cpu(memoria.cola_listos, cpu) 
                
                # 3. Devuelve P1 (el expropiado) a la cola
                memoria.cola_listos.append(proceso_expropiado)
        #manejo del tiempo
       
        if cpu is not None:
            if cpu.tiempo_res <= 0:
                cola_terminados.append(cpu)
                cpu.estado= 'Terminado'
                print(f'Se actualizo el estado de {cpu.idproceso} a {cpu.estado}')
                cpu = None
            else: cpu.tiempo_res = cpu.tiempo_res - 1
        tiempo_simulacion = tiempo_simulacion + 1
        time.sleep(1) # un segundo 
   
    print("Despues: ", memoria.cola_listos)
#interfaz_grafica.iniciar_interfaz(memoria.Particiones) #inicia la interfaz grafica


#INICIO DEL PROGRAMA#
filas_procesos = lector_csv.lector_csv("procesos.csv")
procesos.cargar_procesos(filas_procesos)
memoria.cargar_particiones() #crea las particiones
simulador()