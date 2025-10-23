#Ejercicio_ejercicio_28
def menu_principal():
    while True:   
        print("------Menú------")
        print("Verificador de par o impar 'calcule y muestre un dato a la vez'")
        print("1. Hacer calculo")
        print("2. Mostrar resultado")
        print("3. Salir")
        print("ingrese el numero de la opcion que desea")
        opcion=int(input())
        match opcion:
            case 1:
                to=calcular()
            case 2:
                mostrar(to)
            case 3:
                salir()
                break#Fin del codigo
            case _:
                print("El numero que ingreso es invalido")

def calcular():#Funcion de calculo y almacenamiento
    print("Ingrese el numero")
    numero=int(input())
    reciduo1=numero//2
    reciduo2=int(reciduo1)
    cosciente1=reciduo2*2
    if numero==cosciente1:
        to="PAR"
    else:
        to="IMPAR"       
    return to

def mostrar(to):#Enseñar el resultado
    print("El numero que ingreso es: " + str(to))

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------
menu_principal()