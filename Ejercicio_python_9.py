#Ejercicio_python_9
def menu_principal():
    while True:
        print("-----Menú-----")
        print("calcular el volumen de un prisma ractangular")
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
    print("Ingrese el largo del prisma rectangular")
    largo=int(input())
    print("Ingrese el ancho")
    ancho=int(input())
    print("ingrese la altura")
    altura=int(input())
    total= largo * ancho * altura
    return total

def mostrar(total):
    print("El volumen del prisma rectangular es de: " + str(total))

def salida():
    print("Que tenga buendia")

menu_principal()