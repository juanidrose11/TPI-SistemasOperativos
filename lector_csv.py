import csv #libreria para leer archivos de .csv

#modulo para leer los archivos csv

def lector_csv(rutaArchivo):
    with open(rutaArchivo, newline='',encoding='utf-8') as archivo:
        lector = csv.reader(archivo, delimiter=',')
        filasProcesos= list(lector) #lo transforma en una lista donde cada elemento es una fila
    return filasProcesos[:11] #ese 11 es para que lea el encabezado y solo 10 procesos
