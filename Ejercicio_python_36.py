#Ejercicio_ejercicio_35
def menu_principal():
    while True:   
        print("------Menú------")
        print("Promedio de 2 numeros 'calcule y muestre un dato a la vez'")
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
    print("Ingrese el primer numero")
    numero1=int(input())
    print("Ingrese el segundo numero")
    numero2=int(input())
    total=(numero1+numero2)/2
    total=float(total)
    return total

def mostrar(total):#Enseñar el resultado
    print("El promedio de 2 numeros es: " + str(total))

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------
menu_principal()