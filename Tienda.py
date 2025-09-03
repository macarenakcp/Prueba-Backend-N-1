from Dispositivo import Dispositivo

#Lista vacia donde se almacenaran los dispositivos en venta
class Tienda:
    def __init__(self):
        self.dispositivos = []

#Método que agrega un dispositivo al catalogo de ventas de la tienda
    def agregar_dispositivo(self, dispositivo):
        print(f"Agregando: {dispositivo.descripcion()}, precio ${dispositivo.get_precio()}")
        self.dispositivos.append(dispositivo)

# Método que muestra todos los dispositivos en venta y calcula la suma total del precio de los dispositivos
    def mostrar_catalogo(self):
        total = 0
        print("-" * 50)
        print("Catálogo de dispositivos:")
        for dispositivo in self.dispositivos:
            print(f"- {dispositivo.descripcion()} | Precio: ${dispositivo.get_precio():,.0f}")
            total += dispositivo.get_precio()
        print(f"Valor total del inventario: ${total:,.0f}")