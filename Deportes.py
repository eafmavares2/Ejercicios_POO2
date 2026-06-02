# ABSTRACCIÓN
class Deporte:

    # ENCAPSULAMIENTO
    def __init__(self, nombre, jugadores):
        self.nombre = nombre
        self.__jugadores = jugadores

    def practicar(self):
        print("Se está practicando un deporte")

    def mostrar_jugadores(self):
        print("Número de jugadores:", self.__jugadores)


# HERENCIA
# Futbol hereda de Deporte.
class Futbol(Deporte):

    # POLIMORFISMO
    def practicar(self):
        print("Se juega fútbol con un balón")


# HERENCIA
# Baloncesto hereda de Deporte.
class Baloncesto(Deporte):

    # POLIMORFISMO
    def practicar(self):
        print("Se juega baloncesto con una canasta")


f1 = Futbol("Fútbol", 11)
b1 = Baloncesto("Baloncesto", 5)

print(" FÚTBOLISTA ")
print(f1.nombre)
f1.practicar()
f1.mostrar_jugadores()

print()

print(" BASQUETBOLISTA ")
print(b1.nombre)
b1.practicar()
b1.mostrar_jugadores()