# ABSTRACCIÓN
class Personal:

    # ENCAPSULAMIENTO
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.__salario = salario

    def trabajar(self):
        print("El personal está trabajando")

    def mostrar_salario(self):
        print("Salario:", self.__salario)


# HERENCIA
# Docente hereda de Personal.
class Docente(Personal):

    # POLIMORFISMO
    def trabajar(self):
        print("El docente está impartiendo clases")


# HERENCIA
# Secretario hereda de Personal.
class Secretario(Personal):

    # POLIMORFISMO
    def trabajar(self):
        print("El secretario organiza documentos")


docente1 = Docente("María", 1200)
secretario1 = Secretario("Carlos", 900)

print(" DOCENTE ")
print(docente1.nombre)
docente1.trabajar()
docente1.mostrar_salario()

print()

print(" SECRETARIO ")
print(secretario1.nombre)
secretario1.trabajar()
secretario1.mostrar_salario()