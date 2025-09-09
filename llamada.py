# Función que sirve para calcular el precio con descuento
def calcular_descuento(precio, descuento=10):
    return precio - (precio * descuento / 100)
total = 0

# ingresar 3 precios de productos 
for i in range(3):
    precio = float(input("Ingrese el precio del producto: "))

    p_final = calcular_descuento(precio)

    print("Precio con descuento:", p_final)
    total += p_final

# Mostrar el total a pagar
print("total a pagar es:", total)