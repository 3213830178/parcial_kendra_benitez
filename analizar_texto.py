# Función para analizar texto
def analizar_texto(*args, **kwargs):
    texto = " ".join(args) 
    
    # Contar vocales
    if kwargs.get("contar_vocales", False):
        total_vocales = 0
        for letra in texto.lower():
            if letra in "aeiou":
                total_vocales += 1
        print("La frase tiene", total_vocales, "vocales.")
    
    # Contar palabras
    if kwargs.get("contar_palabras", False):
        total_palabras = len(texto.split())
        print("La frase tiene", total_palabras, "palabras.")


# pedir la frase al usuario
frase = input("Ingrese una frase: ")

# Preguntar qué desea contar
opcion = input("¿Quieres contar vocales o palabras? (vocales/palabras): ").lower()

# opcion si es vocal o palabra
if opcion == "vocales":
    analizar_texto(frase, contar_vocales=True)
elif opcion == "palabras":
    analizar_texto(frase, contar_palabras=True)
else:
    print("Opción no válida. Intenta con 'vocales' o 'palabras'.")
