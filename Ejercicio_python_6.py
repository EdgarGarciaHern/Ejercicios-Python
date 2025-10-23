#Ejercicio_python_6
def menu_principal():
    while True:
        print("-----Menú-----")
        print("Converti grados a Fahrenheit")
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
    print("Ingrese la temperatura a convertir")
    celsius=int(input())
    total=(celsius * 9/5) + 32
    return total

def mostrar(total):
    print("La temperatura en Fahrenheit es: " + str(total))

def salida():
    print("Que tenga buendia")

menu_principal()