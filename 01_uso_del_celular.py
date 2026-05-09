# P1: pedir las horas de uso del celular
manana = input("Ingresa las horas de uso en la mañana: ")
tarde = input("Ingresa las horas de uso en la tarde: ")
noche = input("Ingresa las horas de uso en la noche: ")

# P2: convertir los datos a números enteros
manana = int(manana)
tarde = int(tarde)
noche = int(noche)

# P3: calcular el total de horas de uso diario
total_horas = manana + tarde + noche

# P4: mostrar el resultado
print(f"Hoy usaste tu celular {total_horas} horas en total")