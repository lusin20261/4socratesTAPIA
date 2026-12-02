print("=====================================")
print("           mi calculadora            ")
print("=====================================")
while True:
    print("")
    print("que operacion deseas realizar")
    print("1 multiplicar")
    print("2 sumar")
    print("3 dividir")
    print("4 restar")
    print("5 salir")
    print("-------------------------")

    opcion = input("elige una opciom")
    if opcion == "1" :
        num1 = input("ingrsa el primer numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print(" el resultado es:",num1*num2)
    elif opcion == "2" :
        num1 = input("ingresa el primer numero:") 
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print(" el resultado es:",num1+num2)
    elif opcion == "3" :
        num1 = input("ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado es",num1/num2)
    elif opcion == "4" :
        num1 = input("ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado es",num1-num2)
    elif opcion == "5" :
        print ("adios gracias por usar mi calculadora")
        break

    else:
        print("opcion incorrecta intentalo otra vez")

        print("==========================")
        print("         HATA PRONTO      ")
        print("==========================")