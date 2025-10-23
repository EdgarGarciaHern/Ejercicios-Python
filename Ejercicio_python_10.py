#Ejercicio_python_10
def menu_principal():
    while True:
        print("-----Menú-----")
        print("Cambio de Kilometros a Millas")
        print("1. Hacer calculo")
        print("2. Mostrar resultados")
        print("3. Salir")
        casso=int(input())
        match casso:
            case 1:
                total=procesar()
            case 2:
                mostrar(total)
            case 3:
                print("Gracias por usar el programa \n")
                salida()
                break

def procesar():
    print("Ingrese la cantidad que desea convertir a Millas")
    km=int(input())
    total=km*0.621371
    return total

def mostrar(total):
    print("La medida en millas es: " + str(total))

def salida():
    print("Que tenga buendia")

menu_principal()