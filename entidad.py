#se define una clase padre para todas las demas
class Entidad: #esta clase sirve para que todas compartan este metodo
    #el metodo lo que hace es mostrar todos los atributos de la clase
    def mostrar_atributos(self): #tambien hace una lista con sus atributos
        listaAtributos = []
        for atributo, valor in self.__dict__.items():
            listaAtributos.append(f"{atributo}: {valor}")
        print(listaAtributos)
        return listaAtributos