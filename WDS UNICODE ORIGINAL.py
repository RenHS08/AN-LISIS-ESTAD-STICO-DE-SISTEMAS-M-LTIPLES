import re

entrada1 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds1.txt"
entrada2 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds2.txt"
entrada3 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds3.txt"
entrada4 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds4.txt"
salida1 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0005.txt"
salida2 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0611.txt"
salida3 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_1217.txt"
salida4 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_1823.txt"

# Expresión regular para detectar letras en el rango (18:24)/ filtro por múltiples.
# Acepta mayúsculas, minúsculas y letras separadas por comas.
pattern = re.compile(r"[A-Za-z]+")
#PARA 00-05
with open(entrada1, "r", encoding="utf-8") as file1, open(salida1, "w", encoding="utf-8") as file2:
    for line in file1:
         # Saltar encabezados y líneas vacías
        if not line.strip() or "RHO" in line:
            continue

        try:
            # Extraer valores
            rho = float(line[52:58].strip())
            coordenadas = float(line[122:131].strip())
            magnitudes = float(line[58:63].strip())
            declinacion = float(line[84:89].strip())
            theta = float(line[39:42].strip())
        except ValueError:
            continue
        # Guardar líneas con RHO <= 6
        if rho <= 6:
            if coordenadas > 20000 and coordenadas < 70000 :
                if magnitudes < 13:
                    if declinacion > -20 and declinacion < 69:
                        if theta != -1 and theta != 999:
                            # Extraer subcadena entre columnas 18 y 24
                            segmento = line[17:19]
                            # Verificar si contiene letras (Aa,Ab o AE, BaBb, etc.)
                            if pattern.search(segmento):
                                file2.write(line)
#PARA 06-11
with open(entrada2, "r", encoding="utf-8") as file1, open(salida2, "w", encoding="utf-8") as file2:
    for line in file1:
         # Saltar encabezados y líneas vacías
        if not line.strip() or "RHO" in line:
            continue

        try:
            # Extraer valores
            rho = float(line[52:58].strip())
            coordenadas = float(line[122:131].strip())
            magnitudes = float(line[58:63].strip())
            declinacion = float(line[84:89].strip())
            theta = float(line[39:42].strip())
        except ValueError:
            continue
        # Guardar líneas con RHO <= 6
        if rho <= 6:
            if coordenadas > 20000 and coordenadas < 70000 :
                if magnitudes < 13:
                    if declinacion > -20 and declinacion < 69:
                        if theta != -1 and theta != 999:
                            # Extraer subcadena entre columnas 18 y 24
                            segmento = line[17:19]
                            # Verificar si contiene letras (Aa,Ab o AE, BaBb, etc.)
                            if pattern.search(segmento):
                                file2.write(line)
#PARA 12-17
with open(entrada3, "r", encoding="utf-8") as file1, open(salida3, "w", encoding="utf-8") as file2:
    for line in file1:
         # Saltar encabezados y líneas vacías
        if not line.strip() or "RHO" in line:
            continue

        try:
            # Extraer valores
            rho = float(line[52:58].strip())
            coordenadas = float(line[122:131].strip())
            magnitudes = float(line[58:63].strip())
            declinacion = float(line[84:89].strip())
            theta = float(line[39:42].strip())
            
        except ValueError:
            continue
        # Guardar líneas con RHO <= 6
        if rho <= 6:
            if coordenadas > 20000 and coordenadas < 70000 :
                if magnitudes < 13:
                    if declinacion > -20 and declinacion < 69:
                        if theta != -1 and theta != 999:
                            # Extraer subcadena entre columnas 18 y 24
                            segmento = line[17:19]
                            # Verificar si contiene letras (Aa,Ab o AE, BaBb, etc.)
                            if pattern.search(segmento):
                                file2.write(line)
#PARA 18-23
with open(entrada4, "r", encoding="utf-8") as file1, open(salida4, "w", encoding="utf-8") as file2:
    for line in file1:
         # Saltar encabezados y líneas vacías
        if not line.strip() or "RHO" in line:
            continue

        try:
            # Extraer valores
            rho = float(line[52:58].strip())
            coordenadas = float(line[122:131].strip())
            magnitudes = float(line[58:63].strip())
            declinacion = float(line[84:89].strip())
            theta = float(line[39:42].strip())
        except ValueError:
            continue
        # Guardar líneas con RHO <= 6
        if rho <= 6:
            if coordenadas > 20000 and coordenadas < 70000 :
                if magnitudes < 13:
                    if declinacion > -20 and declinacion < 69:
                        if theta != -1 and theta != 999:
                            # Extraer subcadena entre columnas 18 y 24
                            segmento = line[17:19]
                            # Verificar si contiene letras (Aa,Ab o AE, BaBb, etc.)
                            if pattern.search(segmento):
                                file2.write(line)


print(" Datos guardados de sistemas múltiples filtrados en sección 00-05 en:", salida1)
print(" Datos guardados de sistemas múltiples filtrados en sección 06-11 en:", salida2)
print(" Datos guardados de sistemas múltiples filtrados en sección 12-17 en:", salida3)
print(" Datos guardados de sistemas múltiples filtrados en sección 18-23 en:", salida4)

