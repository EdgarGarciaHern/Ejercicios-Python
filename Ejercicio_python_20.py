#Ejercicio_ejercicio_19
def menu_principal():
    while True:   
        print("------Menú------")
        print("calcular volumen de un prisma triangular 'calcule y muestre un dato a la vez'")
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
    print("Ingrese la medida de un lado de la base")
    base1=int(input())
    print("Ingrese la medida de el altura de la base")
    base2=int(input())
    area_base=(base1*base2)/2
    print("Ingrese la altura del prisma")
    altura=int(input())
    total=area_base*altura
    return total

def mostrar(total):#Enseñar el resultado
    print(" El area del prisma triangular es de: " + str(total))

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------
menu_principal()