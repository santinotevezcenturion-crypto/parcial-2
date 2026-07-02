from mostrar import *
from inputs import *
from funciones import *


def mostrar_menu():

    matriz_notas = []
    notas_cargadas = False
    carga_manual = False
    
    while True:

        print_principal()
        opcion = ingresar_entero("Ingrese una opcion: ", "Opcion invalida")

        match opcion:
            case 1: 
                print_sub_menu1()

                eleccion = ingresar_mini_entero("Ingrese una opcion: ", "Opcion invalida")

                match eleccion:
                    case 1:
                        matriz_notas = cargar_notas_secuencial()
                        notas_cargadas = True
                        carga_manual = True
                        print("Notas cargadas correctamente.")
                    case 2:
                        matriz_notas = cargar_notas_csv("notas.csv")

                        if len(matriz_notas) > 0:
                            notas_cargadas = True
                            carga_manual = False
                            print("Notas cargadas desde el archivo CSV")
                        else:
                            print("No se pudo cargar las notas desde el archivo CSV")
                        
                    case _:
                        print("Numero invalido")

            case 2:
                if not notas_cargadas:
                    print("Primero hay que cargar las notas en la opcion numero 1")
                else:
                    mostrar_alumnos_desaprobados(matriz_notas)

            case 3: 
                if not notas_cargadas:
                    print("Primero hay que cargar las notas en la opcion numero 1")
                else:
                    mostrar_alumnos_con_aplazos(matriz_notas)

            case 4:
                if not notas_cargadas:
                    print("Primero hay que cargar las notas en la opcion numero 1")
                else:
                    mostrar_porcentaje_aprobados_desaprobados(matriz_notas)
            case 5:
                if not notas_cargadas:
                    print("Primero hay que cargar las notas en la opcion numero 1")
                else:
                    mostrar_trimestre_mejor_promedio(matriz_notas)
            case 6:
                if carga_manual:
                    guardar_notas_csv(matriz_notas)
                
                print("Saliendo del sistema")
                break

            case _: 
                print("opcion invalida")