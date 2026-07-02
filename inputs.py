def ingresar_entero(mensaje: str, mensaje_error: str) -> int:
    numero_entero = input(mensaje)

    while not verificar_cadena_entera(numero_entero) or int(numero_entero) < 1 or int(numero_entero) > 6:
        print(mensaje_error)
        numero_entero = input(mensaje)

    return int(numero_entero)


def ingresar_mini_entero(mensaje: str, mensaje_error: str) -> int:
    numero_entero = input(mensaje)

    while not verificar_cadena_entera(numero_entero) or int(numero_entero) < 1 or int(numero_entero) > 2:
        print(mensaje_error)
        numero_entero = input(mensaje)

    return int(numero_entero)





def verificar_cadena_entera(cadena:str) -> bool:
    # Recorre una cadena caracter por caracter y verifica con ascii si contiene solamente digitos numericos
    if len(cadena) > 0:
        bandera_entero = True
        for i in range(len(cadena)):
            caracter = cadena[i]
            ascii_caracter = ord(caracter)
            if ascii_caracter > 57 or ascii_caracter < 48:
                bandera_entero = False
                break
    else: 
        bandera_entero = False
    return bandera_entero



def ingresar_nota(mensaje: str, mensaje_error: str) -> int:
    nota = input(mensaje)

    while not verificar_cadena_entera(nota) or int(nota) < 1 or int(nota) > 10:
        print(mensaje_error)
        nota = input(mensaje)

    return int(nota)


def cargar_notas_secuencial() -> list:
    matriz_notas = []

    for alumno in range(7):
        fila_notas = []

        print("Alumno", alumno + 1)

        for trimestre in range(3):
            mensaje = "Ingrese la nota del trimestre " + str(trimestre + 1) + ": "
            nota = ingresar_nota(mensaje, "Error. La nota debe ser un numero entero entre 1 y 10.")

            fila_notas.append(nota)

        matriz_notas.append(fila_notas)

    return matriz_notas