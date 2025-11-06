import re
#Programa para filtrar sistemas que tengan órbitas
entrada1 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0611_.txt"
entrada4 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_1217_.txt"
salida1 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0611_note.txt"
salida4 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_1217_note.txt"

# PARA 00-05 - Filtro de nota que INCLUYA "O"
contador1 = 0
with open(entrada1, "r", encoding="utf-8") as file1, open(salida1, "w", encoding="utf-8") as file2:
    for line in file1:
        # Saltar encabezados y líneas vacías
        if not line.strip() or "RHO" in line:
            continue

        try:
            note = line[108:112].strip()
        except:
            continue
        
        if "O" in note:  
            file2.write(line)
            contador1 += 1

# PARA 18-23 - Filtro de nota que INCLUYA "O"
contador4 = 0
with open(entrada4, "r", encoding="utf-8") as file1, open(salida4, "w", encoding="utf-8") as file2:
    for line in file1:
        # Saltar encabezados y líneas vacías
        if not line.strip() or "RHO" in line:
            continue

        try:
            note = line[108:112].strip()
        except:
            continue
        
        if "O" in note:  
            file2.write(line)
            contador4 += 1

print(f" Datos guardados con filtro de nota que INCLUYE 'O' en sección 06-11: {contador1} filas en: {salida1}")
print(f" Datos guardados con filtro de nota que INCLUYE 'O' en sección 12-17: {contador4} filas en: {salida4}")