print("Calculadora")
num1 = int(input("Ingrese un numero"))
num2 = int(input("Ingrese otro nmumero"))
num3 = int(input("Ingrese otro numero"))
while True:
    print("Menu de opciones ")
    print("1- sumar ")
    print("2- restar ")
    print("3- dividir ")
    print("4- Multiplicar ")
    opc = int(input("Ingrese una opcion "))
    if opc == 1:
        print("la suma es: ", num1 + num2 + num3)
        break
    if opc == 2:
        print("la resta es: ", num1 - num2 - num3)
        break
    if opc == 3:
        print("la division es: ", num1 / num2 / num3)
        break
    if opc == 4:
        print("la multiplicacion es: ", num1 * num2 + num3)
        break
            

