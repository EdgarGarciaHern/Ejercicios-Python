#Ejercicio_ejercicio_29
def menu_principal():
    while True:   
        print("------Menú------")
        print("Calcular la circunferencia segun su radio 'calcule y muestre un dato a la vez'")
        print("1. Hacer calculo")
        print("2. Mostrar resultado")
        print("3. Salir")
        print("ingrese el numero de la opcion que desea")
        opcion=int(input())
        match opcion:
            case 1:
                total=calcular()
            case 2:
                mostrar(total)
            case 3:
                salir()
                break#Fin del codigo
            case _:
                print("El numero que ingreso es invalido")

def calcular():#Funcion de calculo y almacenamiento
    print("Ingrese el radio del circulo")
    radio=int(input())
    total=2*3.1416*radio
    return total

def mostrar(total):#Enseñar el resultado
    print("La circunfeerencia es: " + str(total))

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------

menu_principal()