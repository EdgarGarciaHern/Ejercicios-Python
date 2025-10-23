#Ejercicio_ejercicio_33
def menu_principal():
    while True:   
        print("------Menú------")
        print("Convertidor de horas a minutos 'calcule y muestre un dato a la vez'")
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
    print("Ingrese el primer digito")
    primero=int(input())
    print("Ingrese el segundo digito")
    segundo=int(input())
    if segundo==0:
        print("No se puede dividir entre 0")
    elif primero%segundo==0:
        total=(f"{primero} es multiplo de {segundo}")
    else:
        total=(f"{primero} NO es multiplo de {segundo}")   
    return total

def mostrar(total):#Enseñar el resultado
    print(total)

def salir():#Mensaje de salida
    print("Gracias por usar el programa")

#---------------
menu_principal()