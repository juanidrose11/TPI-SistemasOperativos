import csv

with open('procesos.csv', newline='') as archivoL:
    lector = csv.DictReader(archivoL, delimiter=',')  
    for line in lector:
    