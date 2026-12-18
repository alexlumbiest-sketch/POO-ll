# Crear una clase
class Libro:
    pass


libro1 = Libro()
print(type(libro1))


# Crear el constructor de la clase
class Libro:
    def __init__(self, nombre, autor, estado, listaLibro):
        self.nombre = nombre
        self.autor = autor
        self.estado = estado
        self.listaLibro = listaLibro

    def mostrar(self):
        print("Nombre del libro:", self.nombre, "  Autor:", self.autor)

    def cambiar_estado(self, estado1):
        self.estado = estado1

    def mostrarlista(self):
        for e in self.listaLibro:
            print(e)

    def __str__(self):
        return f"nombre: {self.nombre}, autor: {self.autor}, estado: {self.estado}"


libro2 = Libro("Python intermedio", "Sendoval", "Disponible", [])
libro2.mostrar()
print(libro2)

libro2.cambiar_estado("Prestado")
print(libro2)

libro2.cambiar_estado("Disponible")
print(libro2)

print(libro2.nombre)

# Probar mostrarlista con una lista que sí tenga elementos
libro3 = Libro("Java básico", "Torres", "Disponible", ["Capítulo 1", "Capítulo 2", "Capítulo 3"])
libro3.mostrarlista()