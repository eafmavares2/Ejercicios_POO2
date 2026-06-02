# ABSTRACCIÓN
class Vehiculo:

    # ENCAPSULAMIENTO
    def __init__(self, marca, anio):
        self.marca = marca
        self.__anio = anio

    def encender(self):
        print("El vehículo se encendió")

    def mostrar_anio(self):
        print("Año:", self.__anio)


# HERENCIA
# Auto hereda de Vehiculo.
class Auto(Vehiculo):

    # POLIMORFISMO:
    def encender(self):
        print("El auto se encendió con una llave")


# HERENCIA
# Moto hereda de Vehiculo.
class Moto(Vehiculo):

    # POLIMORFISMO:
    def encender(self):
        print("La moto se encendió precionando un botón")


auto1 = Auto("Toyota", 2020)
moto1 = Moto("Yamaha", 2022)

print(" AUTO ")
print(auto1.marca)
auto1.encender()
auto1.mostrar_anio()

print()

print(" MOTO ")
print(moto1.marca)
moto1.encender()
moto1.mostrar_anio()