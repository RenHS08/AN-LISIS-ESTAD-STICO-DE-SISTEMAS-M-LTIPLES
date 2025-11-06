import re
#Programa de filtro de theta, rho, mag pri, mag sec, coord, decl y sistemas múltiples
entrada1 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds1.txt"
entrada2 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds2.txt"
entrada3 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds3.txt"
entrada4 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds4.txt"
salida1 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0005_.txt"
salida2 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0611_.txt"
salida3 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_1217_.txt"
salida4 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_1823_.txt"

# Expresión regular para detectar letras en el rango (18:24)
pattern = re.compile(r"[A-Za-z]+")

# Función para procesar cada archivo
def procesar_archivo(entrada, salida):
    lineas_validas = []
    lineas_buffer = []
    current_id = None
    
    with open(entrada, "r", encoding="utf-8") as file1:
        for line in file1:
            # Saltar encabezados y líneas vacías
            if not line.strip() or "WDS" in line or "Identifier" in line:
                continue

            try:
                theta = float(line[38:42].strip())        # Col 39-42
                rho = float(line[53:58].strip())          # Col 54-58
                magnitud_pri = float(line[58:63].strip()) # Col 59-63 (primaria)
                magnitud_sec = float(line[64:70].strip()) # Col 65-70 (secundaria )
                coordenadas = float(line[122:131].strip())# Col 123-132
                declinacion = float(line[84:89].strip())  # Col 85-89
                        

            except ValueError:
                continue
            
            #  filtros individuales
            if (rho <= 6 and rho != 0 and
                20000 < coordenadas < 70000 and
                magnitud_pri < 13 and
                -20 < declinacion < 69 and
                theta != -1 and theta != 999 and
                magnitud_sec <= 14):
                
                segmento = line[17:19]  # Col 18-19 para letras, separa los sistemas múltiples
                if pattern.search(segmento):
                    # Usar primeros 10 caracteres del identificador para agrupamiento
                    line_id = line[0:10]
                    
                    # Si es el mismo identificador que la anterior, añadir 
                    if line_id == current_id:
                        lineas_buffer.append(line)
                    else:
                        # Si hay líneas en el buffer y son múltiples (más de 1), añadir a válidas
                        if len(lineas_buffer) > 1:
                            lineas_validas.extend(lineas_buffer)
                        
                        # Reiniciar buffer con la nueva línea
                        lineas_buffer = [line]
                        current_id = line_id
    
    # Procesar las últimas líneas del buffer
    if len(lineas_buffer) > 1:
        lineas_validas.extend(lineas_buffer)
    
    # Escribir las líneas válidas al archivo de salida
    with open(salida, "w", encoding="utf-8") as file2:
        for linea in lineas_validas:
            file2.write(linea)
    
    return len(lineas_validas)

# Procesar cada archivo
count1 = procesar_archivo(entrada1, salida1)
count2 = procesar_archivo(entrada2, salida2)
count3 = procesar_archivo(entrada3, salida3)
count4 = procesar_archivo(entrada4, salida4)

print(f" Datos guardados de sistemas múltiples filtrados en sección 00-05: {count1} registros en: {salida1}")
print(f" Datos guardados de sistemas múltiples filtrados en sección 06-11: {count2} registros en: {salida2}")
print(f" Datos guardados de sistemas múltiples filtrados en sección 12-17: {count3} registros en: {salida3}")
print(f" Datos guardados de sistemas múltiples filtrados en sección 18-23: {count4} registros en: {salida4}")