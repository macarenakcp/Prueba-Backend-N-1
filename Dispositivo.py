#Clase Padre con atributos encapsulados
class Dispositivo:
    def __init__(self, marca, modelo, __precio):
        self.marca = marca
        self.modelo = modelo
        self.__precio = __precio

#Variable usada para acceder al precio del dispositivo
    def get_precio(self):
        return self.__precio

#Variable usada para modificar el precio de los dispositivos
    def set_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("El precio tiene que ser mayor a cero")

#Metodo de polimorfismo para la descripcion del dispositivo
    def descripcion(self):
        return f"El dispositivo marca {self.marca}, modelo {self.modelo}"
