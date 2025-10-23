#Ejercicio_python_drive_1
#programa para calcular el area de un triangulo
def menu_principal():
    while True:
        print("-----Menú-----")
        print("Calcular area de un triangulo")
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
    print("Ingrese la medida de la alturea del triangulo")
    altura=int(input())
    print("ingrese la medida de su base ")
    base=int(input())
    total=(altura*base)/2
    return total

def mostrar(total):
    print("La area de su triangulo es de: " + str(total))

def salida():
    print("Que tenga buendia")

menu_principal()