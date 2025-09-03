from Dispositivo import Dispositivo

#Clase Computadora que hereda de Dispositivo y añade el atributo RAM
class Computadora(Dispositivo):
    def __init__(self, marca, modelo, __precio, ram):
        super().__init__(marca, modelo, __precio)
        self.ram = ram

#metodo sobreescrito(polomorfismo) para mostrar la descripcion del computador
    def descripcion(self):
        return f"El computador marca {self.marca}, modelo {self.modelo}, tiene {self.ram}GB de RAM"
