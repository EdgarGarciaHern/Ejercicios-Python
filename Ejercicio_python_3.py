#Ejercicio_python_drive_3
def menu_principal():
    while True:
        print("-----Menú-----")
        print("Calcular area de un rectangulo")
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
    print("Las medidas dedben ser diferentes")
    print("Ingrse la medida del ancho del rectangulo")
    ancho=int(input())
    print("Ingrese la medida de la longitud")
    longitud=int(input())
    total=ancho*longitud
    return total

def mostrar(total):
    print("El area de su rectangulo es de: " + str(total))

def salida():
    print("Que tenga buen dia.")

menu_principal()