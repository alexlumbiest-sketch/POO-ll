# funciones.py

#Declaración de funciones
def saludar():
    print("Hola Alex")


saludar()


#Funciones con parámetros
def calcular_edad(anio_nacimiento, anio_actual):
    print("La edad es:", anio_actual - anio_nacimiento, "años")


a = int(input("Ingrese su año de nacimiento: "))
b = int(input("Ingrese el año actual: "))
calcular_edad(2006, 2026)
calcular_edad(a, b)


#Funciones con retorno
def calcular_iva(precio, iva):
    return precio * iva


resultado = calcular_iva(10, 0.15)
print("El IVA es:", resultado)


#Funciones con valores por defecto
def calcular_iva_defecto(precio, iva=0.15):
    return precio * iva


resultado = calcular_iva_defecto(100)          # usa el 0.15 por defecto
print("El IVA es:", resultado)

resultado = calcular_iva_defecto(100, 0.14)    # usa el 0.14 que le damos
print("El IVA es:", resultado)


#Funciones con listas
def calcular_par(numeros):
    for e in numeros:
        if e % 2 == 0:
            print("El número:", e, "es par")
        else:
            print("El número:", e, "es impar")


lista_numeros = range(0, 10)
calcular_par(lista_numeros)

lista_numeros = range(5, 0, -1)
for e in lista_numeros:
    print(e, end=" ")
print()


#Funciones con tuplas
def suma_numeros(*a):
    return sum(a)


print("La suma es:", suma_numeros(1, 2, 3))


#Funciones con diccionarios
def estudiantes(**lista_estudiante):
    suma_total = 0
    for nombre, edad in lista_estudiante.items():
        print("El estudiante:", nombre, "tiene", edad, "años")
        suma_total += edad

    print("La suma de todas las edades es:", suma_total)


estudiantes(Alex=20, Juan=26, Maria=30, Giane=30, Andres=40, David=18)


