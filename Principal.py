from Tienda import Tienda
from Dispositivo_computadora import Computadora
from Dispositivo_tablet import Tablet
from Dispositivo_telefono import Telefono 

class main():
    tienda = Tienda()

    # Crear los dispositivos
    computadora = Computadora("Dell", "XPS 13", 250000, "16")
    telefono = Telefono("Samsung", "Galaxy S21", 800000, "12")
    tablet = Tablet("Apple", "iPad Pro", 120000, "11")

    # Usar el setter para modificar el precio del telefono
    telefono.set_precio(700000)

    # Agregar los dispositivos a la tienda
    tienda.agregar_dispositivo(computadora)
    tienda.agregar_dispositivo(telefono)
    tienda.agregar_dispositivo(tablet)

    # Mostrar el catálogo
    tienda.mostrar_catalogo()

if __name__ == "__main__":
           main()

