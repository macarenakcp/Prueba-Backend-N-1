from Dispositivo import Dispositivo

#Clase telefono que hereda de Dispositivo y añade el atributo camara
class Telefono(Dispositivo):
    def __init__(self, marca, modelo, __precio, camara):
        super().__init__(marca, modelo, __precio)
        self.camara = camara
        
#metodo sobreescrito(polomorfismo) para mostrar la descripcion del telefono
    def descripcion(self):
        return f"El telefono marca {self.marca}, modelo {self.modelo}, tiene una camara de {self.camara} MP"