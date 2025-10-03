import interfaz_grafica #importa el modulo interfaz.py
import particiones # importa el modulo particiones.py


#INICIO#
particiones.cargar_particiones() #crea las particiones
interfaz_grafica.iniciar_interfaz(particiones.Particiones) #inicia la interfaz grafica