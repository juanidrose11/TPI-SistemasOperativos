import interfaz_grafica #importa el modulo interfaz.py
import memoria # importa el modulo particiones.py

#INICIO DEL PROGRAMA#
memoria.cargar_particiones() #crea las particiones
interfaz_grafica.iniciar_interfaz(memoria.Particiones) #inicia la interfaz grafica
