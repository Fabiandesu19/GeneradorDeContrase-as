
print("================================")
print(" GENERADOR DE CONTRASEÑAS")
print("================================")

continuar = "S"

while continuar == "S":

    print("\nSeleccione el tipo de caracteres:")
    print("1. Letras")
    print("2. Letras y numeros")
    print("3. Letras, numeros y simbolos")

    opcion = int(input("Ingrese una opcion: "))

    longitud = int(input("Ingrese la longitud (6 a 12): "))

    if longitud >= 6 and longitud <= 12:

        if opcion == 1:
            caracteres = "ABCabcDEFdef"

        elif opcion == 2:
            caracteres = "ABCabc123456"

        elif opcion == 3:
            caracteres = "ABCabc123@#$"

        else:
            caracteres = ""

        if caracteres != "":

            contraseña = ""
            i = 0

            while i < longitud:
                posicion = i % len(caracteres)
                contraseña = contraseña + caracteres[posicion]
                i = i + 1

            print("\nSu contrasena es:", contraseña)

        else:
            print("Opcion incorrecta")

    else:
        print("La longitud debe estar entre 6 y 12")

    continuar = input("\nDesea generar otra contraseña? S/N: ")
    continuar = continuar.upper()

print("Gracias por utilizar el programa")
