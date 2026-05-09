# P1: pedir las horas de sueño de cada día
dia_1 = input("Ingresa las horas del día 1: ")
dia_2 = input("Ingresa las horas del día 2: ")
dia_3 = input("Ingresa las horas del día 3: ")

# P2: convertir los datos a números enteros
dia_1 = int(dia_1)
dia_2 = int(dia_2)
dia_3 = int(dia_3)

# P3: calcular el total de horas dormidas
total_horas = dia_1 + dia_2 + dia_3

# P4: mostrar el resultado
print(f"Dormiste un total de {total_horas} horas en 3 días")