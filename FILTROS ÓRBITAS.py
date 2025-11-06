#programa que busca coincidencias entre los dos archivos (de órbitas y filtradas del WDS)
#y genera un archivo con las coincidencias y que cumplen filtro 
#(info de órbitas e info de WDS)y otro con los datos sobrantes del archivo filtrado (errores))

archivo1 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0005_note.txt"
#archivo1 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_1823_note.txt"

archivo2 = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wdsorbits - copia.txt" 
archivo_salida = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\interseccion_filtrada0005.txt"
archivo_no_coincidentes = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\datos_sobrantes.txt"
archivo_orbitas_ud = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0005_orbitas_sc.txt"
archivo_orbitas_wds = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\RESULTADOS\estrellas_filtradas_0005_orbitas_wds.txt"

#Leer archivo1 y guardar identificadores y líneas completas
ids_y_lineas_archivo1 = {}  # Diccionario para guardar ID > línea completa del archivo1
conjunto_ids_archivo1 = set()

with open(archivo1, "r", encoding="utf-8") as f1:
    for line in f1:
        if not line.strip():  # saltar líneas vacías
            continue
        # Extraer columna 1:10 (10 caracteres) - índices 0:9
        if len(line) >= 10:
            id1 = line[0:10].strip()  # Primeros 10 caracteres (posiciones 0-9)
            conjunto_ids_archivo1.add(id1)
            ids_y_lineas_archivo1[id1] = line  # Guardar la línea completa

# Leer archivo2 y procesar coincidencias con filtro 
ids_coincidentes_ud = set()  # IDs que coinciden 
lineas_coincidentes_archivo2 = []  # Todas las líneas coincidentes del archivo2
lineas_coincidentes_ud_archivo2 = []  # Líneas del archivo2 
with open(archivo2, "r", encoding="utf-8") as f2, open(archivo_salida, "w", encoding="utf-8") as out:
    for line in f2:
        if not line.strip():
            continue
        
        # Verificar si tiene suficiente longitud para columnas 20-29
        if len(line) < 29:
            continue
            
        id2 = line[19:29].strip()  # Posiciones 19-28 (10 caracteres)
        
        if id2 in conjunto_ids_archivo1:
            # Guardar en archivo de coincidencias generales
            out.write(line)
            lineas_coincidentes_archivo2.append(line)
            
            # Verificar filtro (columnas 234-235, índices 233-234)
            if len(line) >= 235:
                valor_ud = line[233:235].strip()
                if valor_ud in ['1', '2']:
                    ids_coincidentes_ud.add(id2)
                    lineas_coincidentes_ud_archivo2.append(line)

# Guardar datos no coincidentes del archivo1 (algun error)
with open(archivo_no_coincidentes, "w", encoding="utf-8") as out_sobrantes:
    for id1, linea_completa in ids_y_lineas_archivo1.items():
        if id1 not in set([line[19:29].strip() for line in lineas_coincidentes_archivo2]):
            out_sobrantes.write(linea_completa)

# guardar achivo2 coincidentes con archivo1 
with open(archivo_orbitas_ud, "w", encoding="utf-8") as out_orbitas_ud:
    for line in lineas_coincidentes_ud_archivo2:
        out_orbitas_ud.write(line)

# Guardar archivo1 coincidentes con archivo2 
with open(archivo_orbitas_wds, "w", encoding="utf-8") as out_orbitas_wds:
    for id1, linea_completa in ids_y_lineas_archivo1.items():
        if id1 in ids_coincidentes_ud:
            out_orbitas_wds.write(linea_completa)

print(f"Resultados coincidentes generales guardados en: {archivo_salida}") #los q tienen orbita pero del SC 
print(f"Datos no coincidentes guardados en: {archivo_no_coincidentes}") #debe ser vacío
print(f"Archivo2 coincidentes guardados en: {archivo_orbitas_ud}") #los que tienen órbitas filtradas del SC
print(f"Archivo1 coincidentes guardados en: {archivo_orbitas_wds}") #los que tienen órbitas filtradas del WDS

# Verificación de resultados
with open(archivo_salida, "r", encoding="utf-8") as f:
    lineas_coincidentes = f.readlines()
    print(f"Líneas coincidentes totales: {len(lineas_coincidentes)}")

with open(archivo_no_coincidentes, "r", encoding="utf-8") as f:
    lineas_sobrantes = f.readlines()
    print(f"Líneas no coincidentes (sobrantes): {len(lineas_sobrantes)}")

with open(archivo_orbitas_ud, "r", encoding="utf-8") as f:
    lineas_orbitas_ud = f.readlines()
    print(f"Líneas Archivo2: {len(lineas_orbitas_ud)}")

with open(archivo_orbitas_wds, "r", encoding="utf-8") as f:
    lineas_orbitas_wds = f.readlines()
    print(f"Líneas Archivo1 coincidentes: {len(lineas_orbitas_wds)}")

