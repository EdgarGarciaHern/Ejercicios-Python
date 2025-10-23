#Ejercicio_python_8
def menu_principal():
    while True:
        print("-----Menú-----")
        print("calcular area de un trapecio")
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
    print("Ingrese la base mayor de su trapecio")
    base1=int(input())
    print("Ingrese la base menor")
    base2=int(input())
    print("ingrese la altura")
    altura=int(input())
    total= ((base2+base1)*altura)/2
    return total

def mostrar(total):
    print("El volumen del cilindro es de: " + str(total))

def salida():
    print("Que tenga buendia")

menu_principal()