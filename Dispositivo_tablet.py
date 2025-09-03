from Dispositivo import Dispositivo

#Clase tablet que hereda de Dispositivo y añade el atributo pulgadas
class Tablet(Dispositivo):
    def __init__(self, marca, modelo, __precio, pulgadas):
        super().__init__(marca, modelo, __precio)
        self.pulgadas = pulgadas

#metodo sobreescrito(polomorfismo) para mostrar la descripcion de la tablet
    def descripcion(self):
        return f"La tablet marca {self.marca}, modelo {self.modelo}, tiene una pantalla de {self.pulgadas} pulgadas"