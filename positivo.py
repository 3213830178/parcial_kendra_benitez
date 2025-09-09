
#aqui se debe ingresar el numero entero  positivo

num=int(input("ingrese el numero entero positivo: "))

#contar numero primos

cont_primo = 0

# Verificar que el número sea positivo
if num > 1:
    print("Numeros primos hasta", num, ":")

     # Ciclo para recorrer desde 2 hasta el número ingresado
    for i in range(2, num + 1):
        es_primo = True
          
        # Verificar si el número tiene divisores

        for k in range(2, i):
            if i % k == 0:
                es_primo = False
                break  # Si encuentra un divisor al numero que ingresaste, no es primo

        # Si es primo, se imprime y se aumenta el contador
        if es_primo:
            print(i, end=" ")
            cont_primo += 1

    # se imprime la cantidad de primos encontrados
    print("\nCantidad de numeros primos encontrados:", cont_primo)
else:
    print("Por favor ingrese un numero mayor que uno.")
