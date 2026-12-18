def mostrar_pregunta(numero, enunciado, codigo, respuesta):
    print(f"\n----- PREGUNTA {numero} -----")
    print(enunciado)
    if codigo != "":
        print()
        print(codigo)
    print(f"\nRespuesta correcta: {respuesta}")



def pregunta_1():
    mostrar_pregunta(
        1,
        "¿Qué imprime el siguiente código?",
        "print(type(10.0))",
        "<class 'float'>",
    )


def pregunta_2():
    mostrar_pregunta(
        2,
        "¿Qué imprime el siguiente código?",
        'print("ab" * 3)',
        "ababab",
    )


def pregunta_3():
    mostrar_pregunta(
        3,
        "¿Qué imprime el siguiente código?",
        "a = [1, 2, 3]\nb = a\nb[0] = 5\nprint(a)",
        "[5, 2, 3]",
    )


def pregunta_4():
    mostrar_pregunta(
        4,
        "¿Qué imprime el siguiente código?",
        'ciudad = "Paute y"\nprint(ciudad[-1].upper())',
        "Y",
    )


def pregunta_5():
    mostrar_pregunta(
        5,
        "¿Qué imprime el siguiente código?",
        'socio = {"nombre": "Ana", "saldo": 120}\nprint(socio.get("correo", "Sin correo"))',
        "Sin correo",
    )


def pregunta_6():
    mostrar_pregunta(
        6,
        "¿Qué imprime el siguiente código?",
        'saldo = 350\nif saldo >= 1000:\n    print("Oro")\nelif saldo >= 100:\n    print("Plata")\nelse:\n    print("Básica")',
        "Plata",
    )


def pregunta_7():
    mostrar_pregunta(
        7,
        "¿Qué imprime el siguiente código?",
        'for i in range(1, 10, 3):\n    print(i, end=" ")',
        "1 4 7",
    )


def pregunta_8():
    mostrar_pregunta(
        8,
        "¿Qué imprime el siguiente código?",
        'for n in [1, 2, 3, 4]:\n    if n == 3:\n        break\n    print(n, end=" ")',
        "1 2",
    )


def pregunta_9():
    mostrar_pregunta(
        9,
        "¿Cuántas veces se imprime «*» en el siguiente código?",
        'for i in range(3):\n    for j in range(2):\n        print("*", end="")',
        "6",
    )


def pregunta_10():
    mostrar_pregunta(
        10,
        "¿Qué imprime el siguiente código?",
        'for i in range(3, 0, -1):\n    print(i, end=" ")',
        "3 2 1",
    )


def pregunta_11():
    print("\n----- PREGUNTA 11 -----")
    print("Estadística de notas :")
    print("Dada la lista notas = [8.5, 6.0, 9.75, 4.5, 7.0, 10.0, 5.25],")
    print("calcule con un ciclo (sin usar sum, max ni min): el promedio con")
    print("2 decimales, la nota más alta, la más baja y cuántos estudiantes")
    print("aprobaron (nota >= 7).")
    print("\nRespuesta correcta:")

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


# Menu de preguntas 
OPCION_VOLVER = 12


def menu_preguntas():
    while True:
        print("\n===== MENU DE PREGUNTAS =====")
        print("1.  Pregunta 1  ")
        print("2.  Pregunta 2  ")
        print("3.  Pregunta 3  ")
        print("4.  Pregunta 4  ")
        print("5.  Pregunta 5  ")
        print("6.  Pregunta 6  ")
        print("7.  Pregunta 7  ")
        print("8.  Pregunta 8  ")
        print("9.  Pregunta 9  ")
        print("10. Pregunta 10 ")
        print("11. Pregunta 11 ")
        print(f"{OPCION_VOLVER}. Volver al menu principal")

        opcion = input("Elija una opción: ")

        if not opcion.isdigit():
            print("Ingrese solo números.")
            continue

        opcion = int(opcion)

        if opcion == 1:
            pregunta_1()
        elif opcion == 2:
            pregunta_2()
        elif opcion == 3:
            pregunta_3()
        elif opcion == 4:
            pregunta_4()
        elif opcion == 5:
            pregunta_5()
        elif opcion == 6:
            pregunta_6()
        elif opcion == 7:
            pregunta_7()
        elif opcion == 8:
            pregunta_8()
        elif opcion == 9:
            pregunta_9()
        elif opcion == 10:
            pregunta_10()
        elif opcion == 11:
            pregunta_11()
        elif opcion == OPCION_VOLVER:
            break
        else:
            print("Opción no válida.")


# Menu principal
def menu_principal():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Ingrese el nombre")
        print("2. Menú de preguntas")
        print("3. Salir") 

        opcion = input("Elija una opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre: ").strip().title()
            print(f"¡Bienvenido, {nombre}!")
        elif opcion == "2":
            menu_preguntas()
        elif opcion == "3":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida.")


menu_principal()
