from funciones import *

temperaturas = []

opcion = 0

while opcion != 8:
    print("1. Agregar")
    print("2. Ver temperaturas")
    print("3. Calcular promedio")
    print("4. Buscar mayor")
    print("5. Buscar menor")
    print("6. Contar temperatura")
    print("7. Ordenar temperaturas (Metodo Burbuja)")
    print("8. Salir")

    opcion = int(input("\nSeleccione una opcion: "))
    if opcion == 1:
        agregar_temperaturas(temperaturas)
    elif opcion == 2:
        ver_temperaturas(temperaturas)
    elif opcion == 3:
        calcular_promedio(temperaturas)
    elif opcion == 4:
        buscar_menor(temperaturas)
    elif opcion == 5:
        buscar_menor(temperaturas)
    elif opcion == 6:
        contar_temperatura(temperaturas)
    elif opcion == 7:
        ordenar_burbuja(temperaturas)
    elif opcion == 8:
        print("Programa finalizado. Hasta luego")
    else:
        print("Opcion incorrecta.")