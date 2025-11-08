# modulo main
import memoria
import interfaz_grafica

# INICIO DEL PROGRAMA
memoria.cargar_particiones()  # crea las particiones
interfaz_grafica.iniciar_interfaz(memoria.Particiones)