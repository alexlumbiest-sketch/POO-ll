#Cuenta regresiva de 10 a 1
for i in range(10, 0, -1):
    print(i)

#Numeros del 1 al 100
for i in range(1, 101):
    if i % 2 == 0:
        print(f"{i} es par")
    else:
        print(f"{i} es impar")

#Recorrer la lista de notas
notas = [6, 8, 9, 10, 3]
for elemento in notas:
    print(elemento)