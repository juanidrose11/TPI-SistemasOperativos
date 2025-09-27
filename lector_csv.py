import csv #libreria para leer archivos de .csv

#lector de archivos csv
def lector_csv(rutaArchivo):
    with open(rutaArchivo, newline='', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo, delimiter=',') #lee el archivo csv y lo convierte en un diccionario
        filas = list(lector) #transforma el lector en una lista de diccionarios
        for fila in filas:
            print(fila) #imprime cada fila del archivo csv
    return filas #devuelve la lista de diccionarios