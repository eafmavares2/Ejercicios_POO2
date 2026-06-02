# ABSTRACCIÓN:
class Personaje:

    # ENCAPSULAMIENTO:
    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.__vida = vida

    def atacar(self):
        print("El personaje ataca")

    def mostrar_vida(self):
        print("Vida:", self.__vida)


# HERENCIA:
# Guerrero hereda de Personaje.
class Guerrero(Personaje):

    # POLIMORFISMO:
    def atacar(self):
        print("El guerrero ataca con espada")


# HERENCIA:
# Mago hereda de Personaje.
class Mago(Personaje):

    # POLIMORFISMO:
    def atacar(self):
        print("El mago lanza un hechizo")


g1 = Guerrero("Aragorn", 100)
m1 = Mago("Gandalf", 80)

print(" GUERRERO ")
print(g1.nombre)
g1.atacar()
g1.mostrar_vida()

print()

print(" MAGO ")
print(m1.nombre)
m1.atacar()
m1.mostrar_vida()