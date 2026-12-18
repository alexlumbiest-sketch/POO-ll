
# Correcion   

# Pregunta 1
print("Pregunta 1:")
print(type(10.0))

# Pregunta 2
print("\nPregunta 2:")
print("ab" * 3)

# Pregunta 3
print("\nPregunta 3:")
a = [1, 2, 3]
b = a
b[0] = 5
print(a)

# Pregunta 4
print("\nPregunta 4:")
ciudad = "Paute y"
print(ciudad[-1].upper())

# Pregunta 5
print("\nPregunta 5:")
socio = {"nombre": "Ana", "saldo": 120}
print(socio.get("correo", "Sin correo"))

# Pregunta 6
print("\nPregunta 6:")
saldo = 350
if saldo >= 1000:
    print("Oro")
elif saldo >= 100:
    print("Plata")
else:
    print("Básica")

# Pregunta 7
print("\nPregunta 7:")
for i in range(1, 10, 3):
    print(i, end=" ")
print()

# Pregunta 8
print("\nPregunta 8:")
for n in [1, 2, 3, 4]:
    if n == 3:
        break
    print(n, end=" ")
print()

# Pregunta 9
print("\nPregunta 9:")
contador = 0
for i in range(3):
    for j in range(2):
        print("*", end="")
        contador += 1
print()
print("Veces que se imprime *:", contador)

# Pregunta 10
print("\nPregunta 10:")
for i in range(3, 0, -1):
    print(i, end=" ")
print()

# Pregunta 11
print("\nPregunta 11:")
notas = [8.5, 6.0, 9.75, 4.5, 7.0, 10.0, 5.25]

suma = 0
cantidad = 0
mas_alta = notas[0]
mas_baja = notas[0]
aprobados = 0

for nota in notas:
    suma += nota
    cantidad += 1
    if nota > mas_alta:
        mas_alta = nota
    if nota < mas_baja:
        mas_baja = nota
    if nota >= 7:
        aprobados += 1

promedio = suma / cantidad

print(f"Promedio: {promedio:.2f}")
print(f"Nota más alta: {mas_alta}")
print(f"Nota más baja: {mas_baja}")
print(f"Estudiantes aprobados: {aprobados}")