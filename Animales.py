# ABSTRACCIÓN
class Animal:

    # ENCAPSULAMIENTO
    def __init__(self, nombre, raza):
        self.nombre = nombre
        self.__edad = raza

    def hacer_sonido(self):
        print("El animal hace un sonido")

    def mostrar_edad(self):
        print("Su raza es:", self.__edad)


# HERENCIA
# Perro hereda de Animal.
class Perro(Animal):

    # POLIMORFISMO:
    def hacer_sonido(self):
        print("Guau Guau")


# HERENCIA
# Gato hereda de Animal.
class Gato(Animal):

    # POLIMORFISMO
    def hacer_sonido(self):
        print("Miau Miau")


perro1 = Perro("Firulais", "golden")
gato1 = Gato("Michi", "egipcio" )

print(" PERRO ")
print(perro1.nombre)
perro1.hacer_sonido()
perro1.mostrar_edad()

print()

print(" GATO ")
print(gato1.nombre)
gato1.hacer_sonido()
gato1.mostrar_edad()