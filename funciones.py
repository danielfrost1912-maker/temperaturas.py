def agregar_temperaturas(temperaturas):
    cantidad = int(input("¿Cuantas temperaturas desea agregar?: "))
    for i in range(cantidad):
        temperatura = float(input(f"Ingrese la temperatura {i + 1}: "))
        temperaturas.append(temperatura)
        print("Temperaturas agregadas correctamente.")

def ver_temperaturas(temperaturas):
    if len(temperaturas) == 0:
        print("No hay temperaturas cargadas.")
    else:
        print("\nLista de temperaturas:")
        for i, temperatura in enumerate(temperaturas):
            print(f"{i + 1}.{temperatura}ºC")

def calcular_promedio(temperaturas):
    if len(temperaturas) == 0:
        print("No hay temperaturas para calcular el promedio.")
    else:
        promedio = sum(temperaturas) / len(temperaturas)
        print(f"El promedio es: {promedio:.2f}ºC")

def buscar_mayor(temperaturas):
    if len(temperaturas) == 0:
        print("No hay temperaturas cargadas.")
    else:
        mayor = max(temperaturas)
        print(f"La temperatura mayor es: {mayor}ºC")
        