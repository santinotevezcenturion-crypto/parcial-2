from inputs import *
import os



def convertir_linea_csv_a_fila(linea: str) -> list:
    fila = []
    numero_actual = ""

    for i in range(len(linea)):
        caracter = linea[i]

        if caracter == ",":
            if verificar_cadena_entera(numero_actual):
                nota = int(numero_actual)

                if nota >= 1 and nota <= 10:
                    fila.append(nota)
                    numero_actual = ""
                else:
                    fila = []
                    return fila
            else:
                fila = []
                return fila

        elif caracter != "\n" and caracter != "\r":
            numero_actual += caracter

    if verificar_cadena_entera(numero_actual):
        nota = int(numero_actual)

        if nota >= 1 and nota <= 10:
            fila.append(nota)
        else:
            fila = []
    else:
        fila = []

    return fila


def cargar_notas_csv(ruta_archivo: str) -> list:
    matriz_notas = []

    if os.path.exists(ruta_archivo):
        archivo = open(ruta_archivo, "r")

        for linea in archivo:
            fila = convertir_linea_csv_a_fila(linea)

            if len(fila) == 3:
                matriz_notas.append(fila)

        archivo.close()
    else:
        print("No se encontro el archivo.")

    return matriz_notas






def mostrar_alumnos_desaprobados(matriz_notas: list):
    hay_desaprobados = False

    for alumno in range(len(matriz_notas)):
        alumno_desaprobado = False

        for trimestre in range(len(matriz_notas[alumno])):
            if matriz_notas[alumno][trimestre] < 7:
                alumno_desaprobado = True
                break

        if alumno_desaprobado:
            print("Alumno", alumno + 1, "desaprobado")
            hay_desaprobados = True

    if not hay_desaprobados:
        print("No hay alumnos desaprobados.")







def mostrar_alumnos_con_aplazos(matriz_notas: list):
    hay_aplazos = False

    for alumno in range(len(matriz_notas)):
        alumno_con_aplazo = False

        for trimestre in range(len(matriz_notas[alumno])):
            if matriz_notas[alumno][trimestre] < 4:
                alumno_con_aplazo = True
                break

        if alumno_con_aplazo:
            print("Alumno", alumno + 1, "con aplazo")
            hay_aplazos = True

    if not hay_aplazos:
        print("No hay alumnos con aplazos")




def mostrar_porcentaje_aprobados_desaprobados(matriz_notas: list):
    cantidad_aprobados = 0
    cantidad_desaprobados = 0

    for alumno in range(len(matriz_notas)):
        alumno_desaprobado = False

        for trimestre in range(len(matriz_notas[alumno])):
            if matriz_notas[alumno][trimestre] < 7:
                alumno_desaprobado = True
                break
        if alumno_desaprobado:
            cantidad_desaprobados += 1
        else:
            cantidad_aprobados += 1
    total_alumnos = len(matriz_notas)

    porcentaje_aprobados = cantidad_aprobados * 100 / total_alumnos
    porcentaje_desaprobados = cantidad_desaprobados * 100 / total_alumnos

    print("Porcentaje de aprobados:", porcentaje_aprobados, "%")
    print("Porcentaje de desaprobados:", porcentaje_desaprobados, "%")






def mostrar_trimestre_mejor_promedio(matriz_notas: list):
    promedios = []

    for trimestre in range(3):
        suma = 0

        for alumno in range(len(matriz_notas)):
            suma += matriz_notas[alumno][trimestre]

        promedio = suma / len(matriz_notas)
        promedios.append(promedio)

    mejor_promedio = promedios[0]

    for i in range(len(promedios)):
        if promedios[i] > mejor_promedio:
            mejor_promedio = promedios[i]

    print("Mejor promedio:", mejor_promedio)

    for i in range(len(promedios)):
        if promedios[i] == mejor_promedio:
            print("Trimestre", i + 1)





from datetime import datetime


def guardar_notas_csv(matriz_notas: list):
    fecha_actual = datetime.now()

    if fecha_actual.day < 10:
        dia = "0" + str(fecha_actual.day)
    else:
        dia = str(fecha_actual.day)

    if fecha_actual.month < 10:
        mes = "0" + str(fecha_actual.month)
    else:
        mes = str(fecha_actual.month)

    anio = str(fecha_actual.year)

    nombre_archivo = dia + "-" + mes + "-" + anio + ".csv"

    archivo = open(nombre_archivo, "w")

    for alumno in range(len(matriz_notas)):
        linea = ""

        for trimestre in range(len(matriz_notas[alumno])):
            linea += str(matriz_notas[alumno][trimestre])

            if trimestre < len(matriz_notas[alumno]) - 1:
                linea += ","

        archivo.write(linea + "\n")

    archivo.close()

    print("Archivo guardado:", nombre_archivo)