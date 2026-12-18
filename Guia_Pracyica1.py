from datetime import date

ARCHIVO_LIBROS = "libros.txt"
ARCHIVO_PRESTAMOS = "prestamos.txt"

LIBROS_INICIALES = [
    (1, "Python para todos", "Charles Severance"),
    (2, "Aprende Java", "Ana Torres"),
    (3, "Bases de datos", "Carlos Mora"),
]


class Libro:
    def __init__(self, codigo, nombre, autor, estado="Disponible"):
        self.codigo = codigo
        self.nombre = nombre
        self.autor = autor
        self.estado = estado

    def mostrar(self):
        """Imprime el libro como una fila de la tabla."""
        print(f"{self.codigo:<8}{self.nombre:<28}{self.autor:<22}{self.estado:<12}")

    def cambiar_estado(self, estado1):
        self.estado = estado1

    def a_linea(self):
        """Texto para guardar el libro en el archivo."""
        return f"{self.codigo},{self.nombre},{self.autor},{self.estado}\n"

    def __str__(self):
        return f"nombre: {self.nombre}, autor: {self.autor}, estado: {self.estado}"


class Prestamo:
    def __init__(self, numero, codigo, estudiante, fecha, estado="Activo"):
        self.numero = numero
        self.codigo = codigo
        self.estudiante = estudiante
        self.fecha = fecha
        self.estado = estado

    def cambiar_estado(self, estado1):
        self.estado = estado1

    def a_linea(self):
        """Texto para guardar el préstamo en el archivo."""
        return f"{self.numero},{self.codigo},{self.estudiante},{self.fecha},{self.estado}\n"

    def __str__(self):
        return f"préstamo #{self.numero}: libro {self.codigo}, estudiante {self.estudiante}, estado {self.estado}"


def guardar_libros(libros):
    """Escribe todos los libros en libros.txt, una línea por libro."""
    with open(ARCHIVO_LIBROS, "w", encoding="utf-8") as archivo:
        for libro in libros:
            archivo.write(libro.a_linea())


def guardar_prestamos(prestamos):
    """Escribe todos los préstamos en prestamos.txt, una línea por préstamo."""
    with open(ARCHIVO_PRESTAMOS, "w", encoding="utf-8") as archivo:
        for p in prestamos:
            archivo.write(p.a_linea())


def cargar_libros():
    """Lee libros.txt. Si no existe, crea los libros iniciales."""
    libros = []
    try:
        with open(ARCHIVO_LIBROS, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(",")
                if len(datos) != 4:
                    continue
                try:
                    codigo = int(datos[0])
                except ValueError:
                    continue
                libros.append(Libro(codigo, datos[1], datos[2], datos[3]))
    except FileNotFoundError:
        for codigo, nombre, autor in LIBROS_INICIALES:
            libros.append(Libro(codigo, nombre, autor))
        guardar_libros(libros)
        print("No se encontró libros.txt: se crearon los libros iniciales.")
    return libros


def cargar_prestamos():
    """Lee prestamos.txt. Si no existe, empieza con una lista vacía."""
    prestamos = []
    try:
        with open(ARCHIVO_PRESTAMOS, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(",")
                if len(datos) != 5:
                    continue
                try:
                    numero = int(datos[0])
                    codigo = int(datos[1])
                except ValueError:
                    continue
                prestamos.append(Prestamo(numero, codigo, datos[2], datos[3], datos[4]))
    except FileNotFoundError:
        guardar_prestamos(prestamos)
    return prestamos


def leer_entero(mensaje):
    """Pide un número entero. Si escriben letras, avisa y devuelve None."""
    try:
        return int(input(mensaje))
    except ValueError:
        print("Error: debe escribir un número entero.")
        return None


def leer_texto(mensaje):
    """Pide un texto, le quita espacios y reemplaza las comas (separan datos)."""
    return input(mensaje).strip().replace(",", " ")


def buscar_por_codigo(libros, codigo):
    """Devuelve el libro con ese código, o None si no existe."""
    for libro in libros:
        if libro.codigo == codigo:
            return libro
    return None


def mostrar_encabezado_libros():
    print(f"\n{'Código':<8}{'Título':<28}{'Autor':<22}{'Estado':<12}")
    print("-" * 70)


def registrar_libro(libros):
    """Opción 1. Devuelve True si se registró el libro."""
    nombre = leer_texto("Título: ")
    autor = leer_texto("Autor: ")

    if nombre == "" or autor == "":
        print("Error: el título y el autor no pueden estar vacíos.")
        return False

    codigo = 1
    for libro in libros:
        if libro.codigo >= codigo:
            codigo = libro.codigo + 1

    nuevo = Libro(codigo, nombre, autor)
    libros.append(nuevo)
    guardar_libros(libros)
    print(f"Libro registrado con el código {codigo}.")
    return True


def mostrar_libros(libros):
    """Opción 2. Devuelve cuántos libros se mostraron."""
    if len(libros) == 0:
        print("No hay libros registrados.")
        return 0

    mostrar_encabezado_libros()
    for libro in libros:
        libro.mostrar()
    return len(libros)


def buscar_libro(libros):
    """Opción 3. Devuelve la lista de libros encontrados."""
    palabra = leer_texto("Palabra a buscar en el título: ")
    if palabra == "":
        print("Error: debe escribir una palabra.")
        return []

    encontrados = []
    for libro in libros:
        if palabra.lower() in libro.nombre.lower():
            encontrados.append(libro)

    if len(encontrados) == 0:
        print("No se encontró ningún libro con esa palabra.")
    else:
        mostrar_encabezado_libros()
        for libro in encontrados:
            libro.mostrar()
    return encontrados


def prestar_libro(libros, prestamos):
    """Opción 4. Devuelve True si se registró el préstamo."""
    codigo = leer_entero("Código del libro: ")
    if codigo is None:
        return False

    libro = buscar_por_codigo(libros, codigo)
    if libro is None:
        print("Error: ese código no existe.")
        return False
    if libro.estado != "Disponible":
        print("Error: el libro ya está prestado.")
        return False

    estudiante = leer_texto("Nombre del estudiante: ")
    if estudiante == "":
        print("Error: el nombre no puede estar vacío.")
        return False

    numero = len(prestamos) + 1
    fecha = date.today().isoformat()

    prestamo = Prestamo(numero, codigo, estudiante, fecha)
    prestamos.append(prestamo)
    libro.cambiar_estado("Prestado")

    guardar_libros(libros)
    guardar_prestamos(prestamos)
    print(f"Préstamo #{numero} registrado.")
    print(libro)
    return True


def devolver_libro(libros, prestamos):
    """Opción 5. Devuelve True si se registró la devolución."""
    codigo = leer_entero("Código del libro a devolver: ")
    if codigo is None:
        return False

    libro = buscar_por_codigo(libros, codigo)
    if libro is None:
        print("Error: ese código no existe.")
        return False
    if libro.estado != "Prestado":
        print("Error: ese libro no está prestado.")
        return False

    for p in prestamos:
        if p.codigo == codigo and p.estado == "Activo":
            p.cambiar_estado("Devuelto")

    libro.cambiar_estado("Disponible")

    guardar_libros(libros)
    guardar_prestamos(prestamos)
    print("Libro devuelto. Ya está disponible.")
    print(libro)
    return True


def mostrar_prestamos(prestamos, libros):
    """Opción 6. Devuelve cuántos préstamos se mostraron."""
    if len(prestamos) == 0:
        print("No hay préstamos registrados.")
        return 0

    print(f"\n{'N°':<5}{'Libro':<28}{'Estudiante':<18}{'Fecha':<12}{'Estado':<10}")
    print("-" * 73)
    for p in prestamos:
        libro = buscar_por_codigo(libros, p.codigo)
        if libro is None:
            nombre = "(libro eliminado)"
        else:
            nombre = libro.nombre
        print(f"{p.numero:<5}{nombre:<28}{p.estudiante:<18}{p.fecha:<12}{p.estado:<10}")
    return len(prestamos)


def reporte_general(libros, prestamos):
    """Opción 7. Devuelve el porcentaje de libros prestados."""
    total = len(libros)
    prestados = 0
    for libro in libros:
        if libro.estado == "Prestado":
            prestados += 1
    disponibles = total - prestados

    activos = 0
    for p in prestamos:
        if p.estado == "Activo":
            activos += 1

    if total > 0:
        porcentaje = prestados / total * 100
    else:
        porcentaje = 0

    print("\n===== REPORTE GENERAL =====")
    print(f"Total de libros:       {total}")
    print(f"Libros disponibles:    {disponibles}")
    print(f"Libros prestados:      {prestados}")
    print(f"Préstamos activos:     {activos}")
    print(f"Porcentaje prestado:   {porcentaje:.1f}%")
    return porcentaje


def mostrar_menu():
    print("\n==================================")
    print("   BIBLIOTECA DIGITAL TEC AZUAY")
    print("==================================")
    print("1. Registrar libro")
    print("2. Mostrar libros")
    print("3. Buscar libro")
    print("4. Prestar libro")
    print("5. Devolver libro")
    print("6. Mostrar préstamos")
    print("7. Reporte general")
    print("8. Salir")


def main():
    libros = cargar_libros()
    prestamos = cargar_prestamos()

    while True:
        mostrar_menu()
        opcion = leer_entero("Elija una opción: ")

        if opcion is None:
            continue

        if opcion == 1:
            registrar_libro(libros)
        elif opcion == 2:
            mostrar_libros(libros)
        elif opcion == 3:
            buscar_libro(libros)
        elif opcion == 4:
            prestar_libro(libros, prestamos)
        elif opcion == 5:
            devolver_libro(libros, prestamos)
        elif opcion == 6:
            mostrar_prestamos(prestamos, libros)
        elif opcion == 7:
            reporte_general(libros, prestamos)
        elif opcion == 8:
            guardar_libros(libros)
            guardar_prestamos(prestamos)
            print("Datos guardados. ¡Hasta luego!")
            break
        else:
            print("Opción fuera de rango: elija un número del 1 al 8.")


main()