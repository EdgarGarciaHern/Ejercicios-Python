#Ejercicio_ejercicio_32
def menu_principal():
    while True:   
        print("------Menú------")
        print("Calcular el 5 porciento de interes segun la de dinero 'calcule y muestre un dato a la vez'")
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
    print("Ingrese la cantidad de dinero de su cuenta")
    dinero=float(input())
    total=dinero*0.05
    return total

def mostrar(total):#Enseñar el resultado
    print("La cantidad de intereses es: " + str(total))

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------
menu_principal()