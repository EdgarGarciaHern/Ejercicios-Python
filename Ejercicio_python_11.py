#Ejercicio_python11
def menu_principal():
    while True:
        print("-----Menú-----")
        print("Calcular el area de un cuadrado")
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
    print("Ingrese la medida un lado del cuadrado")
    lado=int(input())
    total=lado * lado
    return total

def mostrar(total):
    print("El area total es de: " + str(total))

def salida():
    print("Que tenga buendia")

menu_principal()