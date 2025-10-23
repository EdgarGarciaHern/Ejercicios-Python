#Ejercicio_python_2
def menu_principal():
    while True:
        print("-----Menú-----")
        print("Calcular calcular area del circulo")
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

def procesar(): #proceso de calculo
    print("Ingrese el radio del circulo")
    radio=int(input())
    total=3.14*(radio**2)
    return total

def mostrar(total): #mostrar el resultado
    print("El area del circulo es de: " + str(total))

def salida(): #mensaje de salida
    print("Que tenga buendia")

#--------menu-principal------------
menu_principal()