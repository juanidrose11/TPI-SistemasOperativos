import csv #libreria para leer archivos de .csv

#modulo para leer los archivos csv

def lector_csv(rutaArchivo):
    with open(rutaArchivo, newline='',encoding='utf-8') as archivoL:
        lector = csv.reader(archivoL, delimiter=',')  
        filasProcesos= list(lector)
    return filasProcesos
        