#Ejercicio_ejercicio_17
def menu_principal():
    while True:   
        print("------Menú------")
        print("Convertidor de de libras a kilogramos 'calcule y muestre un dato a la vez'")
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
    print("Ingrese la cantidad que desea calcular de libras a kilos")
    libras=int(input())
    total=libras*0.4538
    return total

def mostrar(total):#Enseñar el resultado
    print("El valor total es: " + str(total) + "kl ")

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------
menu_principal()