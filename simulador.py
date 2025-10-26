#modulo de simulador
import time
import entidad
import memoria
import procesos

#procesador SRTF    
def asignar_cpu(cola_listos, cpu_actual):
    if cola_listos:
        cpu_actual = cola_listos[0] #se asigna el proceso al procesador
        cpu_actual.estado = "Ejecucion" #cambia su estado
        cola_listos.remove(cola_listos[0]) #saca el proceso de la cola de listos
        print(f'\n Se cambió el estado del proceso {cola_listos[0].idproceso} a Ejecucion')  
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
    print ("Tiempo de simulacion actual: ", tiempo_simulacion," segundos")
    while (len(cola_terminados) != len(procesos.listaProcesos) - 1) :
        #memoria
        while tiempo_simulacion == procesos.listaProcesos[i].tiempoArribo:
            #asigna el proceso a una particion   
            memoria.best_fit(procesos.listaProcesos[i], memoria.particiones)
            i= i+1
        #cpu
        if memoria.cola_listos and memoria.cola_listos[0].tiempoArribo == tiempo_simulacion:#se fija si hay procesos en la lista y que coincida el tiempo
            if cpu is None:#cpu sin ningun proceso
                cpu = asignar_cpu(memoria.cola_listos, cpu) #pone el nuevo proceso en la cpu  
            elif memoria.cola_listos[0].tiempoIrrupcion < cpu.tiempo_res :#si ya hay un proceso en cpu
                print(f'Se actualizo el estado del proceso {cpu.idproceso}: "{cpu.estado}" a Listo')
                cpu.estado = 'Listo' #cambia el estado del proceso que sale a listo
                memoria.cola_listos.insert(0, cpu) #agrega el proceso que sale de cpu a la cola de listos al principio
                cpu = asignar_cpu(memoria.cola_listos, cpu) #pone el nuevo proceso en la cpu     

        #manejo del tiempo
        cpu.tiempo_res= cpu.tiempo_res - 1
        tiempo_simulacion = tiempo_simulacion + 1
        time.sleep(1) # un segundo 
   
    print("Despues: ",memoria.cola_listos)