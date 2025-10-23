#Ejercicio_ejercicio_20
def menu_principal():
    while True:   
        print("------Menú------")
        print("Convertidor de litros a galones 'calcule y muestre un dato a la vez'")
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
    print("Ingrese la cantidad de litros que desea calcular a galones")
    litro=int(input())
    total=litro*0.264
    return total

def mostrar(total):#Enseñar el resultado
    print("La cantidad de galones es de: " + str(total))

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------
menu_principal()