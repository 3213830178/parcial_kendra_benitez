# Programa para dividir dos números con manejo de errores

try:
    # Pedir los dos números enteros al usuario
    num1 = int(input("Ingrese el primer número entero: "))
    num2 = int(input("Ingrese el segundo número entero: "))

    # realizar la división
    resultado = num1 / num2
    print("El resultado de la división es:", resultado)

# Error cuando el usuario no ingresa un número válido
except ValueError:
    print("error: Debe ingresar numeros enteros.")

# Error cuando el divisor es cero
except ZeroDivisionError:
    print("error: No se puede dividir entre cero.")


