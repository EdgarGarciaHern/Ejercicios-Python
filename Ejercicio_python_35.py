#Ejercicio_ejercicio_34
def menu_principal():
    while True:   
        print("------Menú------")
        print("Verificar que numero es mayor a otro 'calcule y muestre un dato a la vez'")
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
    resultado=numero1-numero2
    if resultado>=1:
        total=(f"el {numero1} es mayor a {numero2}")
    elif resultado==0:
        total=("Los numero son iguales")
    else:
        total=(f"El {numero2} es mayor a {numero1}")

    return total

def mostrar(total):#Enseñar el resultado
    print(total)

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------
menu_principal()