import csv #libreria para leer archivos de .csv


#lector.fieldnames[] selecciona la columna 
#filasProcesos[] selecciona la fila correspondiente  
# filasprocesos[][lector.fieldnames..] la interseccion fila x columna

#lector

def col(i): 
    return lector.fieldnames[i]

with open('procesos.csv', newline='',encoding='utf-8') as archivoL:
    lector = csv.DictReader(archivoL, delimiter=',')  
    filasProcesos= list(lector)
    for i in range(len(filasProcesos)): 
        print(filasProcesos[i][col(1)])
        