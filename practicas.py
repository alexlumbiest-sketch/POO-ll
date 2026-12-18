notas = [10, 9, 8, 5]
print(notas)
notas.append(20)
print(notas)

notas.insert(1,10)
print(notas)

print(len(notas))
print (notas [1])
print (sum(notas))
print (min(notas))
print (max(notas))

notas.remove(9)
print(notas)
notas= sorted(notas)
print(notas)

print (notas[2:3])
print (notas [:2])
print (notas [::-1])


#duplas
meses = ("Enero", "Febrero", "Marzo", "Abril", "Mayo")
print(meses)
print (meses[-1])
meses [3]= 15 # error de dupla

estudiante = {
    "nombre": "Alex Lumbi",
    "edad": 20,
    "correo": "lumbibryan64gmail.com",
    "cedula": "0202662011",
    "notas": [10, 9, 8, 5]
 


}
print (estudiante)
print (estudiante["nombre"])
print (estudiante["notas"])

print (estudiante.get("Nombre"))
print (estudiante.keys  ())



conjuto_a = {1, 2, 3, 4, 5}
conjuto_b = {4, 5, 6, 7, 8}
print (conjuto_a.union(conjuto_b))
print (conjuto_a.intersection(conjuto_b))
