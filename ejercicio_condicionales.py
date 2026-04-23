# Solicitud de datos y aqui hago las variables para el ejercicio
nombre = input("Ingrese el nombre del estudiante: ")
nota = float(input("Ingrese la nota (0 - 100): "))
faltas = int(input("Ingrese la cantidad de faltas: "))
proyecto = input("¿Entregó el proyecto final? (True/False): ")

# Convertir a booleano y donde decidice si es falso o verdadero.
proyecto = True if proyecto == "True" else False

# Validación de la nota
if nota < 0 or nota > 100:
    print("Nota inválida")
else:
    # Clasificación de la nota
    if nota >= 90 and nota <= 100:
        clasificacion = "Excelente"
    elif nota >= 80 and nota < 90:
        clasificacion = "Muy bueno"
    elif nota >= 70 and nota < 80:
        clasificacion = "Bueno"
    elif nota >= 60 and nota < 70:
        clasificacion = "Regular"
    else:
        clasificacion = "Reprobado"

    # Condición para aprobar
    if faltas > 5:
        aprobo = False
    else:
        aprobo = (nota >= 70 and faltas <= 3 and proyecto == True)

    # Operador ternario
    resultado_final = "Pasó el curso" if aprobo else "No pasó el curso"

    # Mostrar resultados
    print("\n--- RESULTADO ---")
    print("Nombre:", nombre)
    print("Clasificación:", clasificacion)
    print("Resultado final:", resultado_final)

    # Condición especial
    if nota == 100 and faltas == 0:
        print("Reconocimiento académico por excelencia")