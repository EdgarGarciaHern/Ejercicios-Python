#Ejercicio_python_13
def menu_principal():
    while True:
        print("-----Menú-----")
        print("Calcular el volumen de una piramide")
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
    print("Ingrese la longitud de la base")
    longitud=int(input())
    print("Ingrese el ancho de la base")
    ancho=int(input())
    area=longitud*ancho
    print("El area de la base es de: " + str(area))
    print("ingrese la altura de la piramide")
    altura=int(input())
    total=(area*altura)/3
    return total

def mostrar(total):
    print("El total a Euros es de: " + str(total))

def salida():
    print("Que tenga buendia")

menu_principal()