from dataclasses import dataclass #libreria para trabajar con clases

#Definicion de estructuras 
@dataclass

#clase para las particiones
class Particion: 
    def __init__(self, par_id, tamaño,estado): #solamente lo que el objeto recibira como parametro
        self.par_id  = par_id  
        self.tamaño =  int(tamaño) 
        self.id_proceso = None 
        self.frag_int= 0 #fragmentacion interna
        self.estado = estado #estado de la particion, si esta libre o ocupada
    def __str__(self):
        return f"ID: {self.par_id} | Tamaño: {self.tamaño} | Estado: {self.estado}"    
    
def cargar_particiones():
    memoria=[]
    P0= Particion('SO', 100, 'Ocupado')
    P1= Particion('P1', 250, 'Libre')
    P2= Particion('P2', 150, 'Libre')    
    P3 = Particion('P3', 50, 'Libre')
    memoria.append(P0)
    memoria.append(P1)
    memoria.append(P2)
    memoria.append(P3)
    return list(memoria)

Particiones=cargar_particiones()
#for i in range(len(Particiones)): #Reportar las particiones cargadas
    #print(Particiones[i].par_id, Particiones[i].tamaño, Particiones[i].estado) 


