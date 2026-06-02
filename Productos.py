# ABSTRACCIÓN:
class Producto:

    # ENCAPSULAMIENTO:
    # El atributo __precio es privado.
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.__precio = precio

    def aplicar_descuento(self):
        print("Descuento aplicado")

    def mostrar_precio(self):
        print("Precio:", self.__precio)


# HERENCIA:
# Electronico hereda de Producto.
class Electronico(Producto):

    # POLIMORFISMO:
    def aplicar_descuento(self):
        print("Descuento del 10% en electrónicos")


# HERENCIA:
# Ropa hereda de Producto.
class Ropa(Producto):

    # POLIMORFISMO:
    def aplicar_descuento(self):
        print("Descuento del 20% en ropa")


e1 = Electronico("Laptop", 1000)
r1 = Ropa("Camiseta", 25)

print(" ELECTRÓNICO ")
print(e1.nombre)
e1.aplicar_descuento()
e1.mostrar_precio()

print()

print(" ROPA ")
print(r1.nombre)
r1.aplicar_descuento()
r1.mostrar_precio()