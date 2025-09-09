

# Calcula el promedio de las notas
def promedio_notas(estudiantes):
    total = 0
    for est in estudiantes:
        total += est["nota"]
    return total / len(estudiantes) if estudiantes else 0

# Retorna el mejor estudiante
def mejor_estudiante(estudiantes):
    mejor = estudiantes[0]
    for est in estudiantes:
        if est["nota"] > mejor["nota"]:
            mejor = est
    return mejor

# Retorna el peor estudiante
def peor_estudiante(estudiantes):
    peor = estudiantes[0]
    for est in estudiantes:
        if est["nota"] < peor["nota"]:
            peor = est
    return peor



estudiantes = []

print("=== Sistema de Gestión de Estudiantes ===")
print("Escriba 'fin' para terminar.\n")

while True:
    nombre = input("Ingrese el nombre del estudiante: ")
    if nombre.lower() == "fin":
        break
    try:
        nota = float(input("Ingrese la nota del estudiante: "))
        estudiantes.append({"nombre": nombre, "nota": nota})
    except ValueError:
        print("Error: La nota debe ser un número.\n")

# se muestra el reporte de los estdudiantes ingresado
if estudiantes:
    print("\n REPORTE FINAL ")
    print("Número de estudiantes:", len(estudiantes))
    print("Promedio de notas:", round(promedio_notas(estudiantes), 2))

    mejor = mejor_estudiante(estudiantes)
    print("Mejor estudiante:", mejor["nombre"], "-", mejor["nota"])

    peor = peor_estudiante(estudiantes)
    print("Peor estudiante:", peor["nombre"], "-", peor["nota"])

    # se ordenar por nota de menor a mayor
    estudiantes.sort(key=lambda x: x["nota"])
    print("\nEstudiantes ordenados por nota (menor a mayor):")
    for est in estudiantes:
        print(f"{est['nombre']} - {est['nota']}")
else:
    print("No se ingresaron estudiantes.")
