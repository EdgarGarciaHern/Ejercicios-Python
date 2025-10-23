#EJercicio_python_7
def menu_principal():
    while True:
        print("-----Menú-----")
        print("Cambio de moneda")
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
    print("Ingrese la cantidad que desea convertir a Euros")
    dolar=int(input())
    total=dolar*0.86
    return total

def mostrar(total):
    print("El total a Euros es de: " + str(total))

def salida():
    print("Que tenga buendia")

menu_principal()