import csv

# Define el archivo de entrada y salida
input_file = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wdscopiareducida.txt"
output_file = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds_catalog.csv"

# Definir las posiciones de columna según la estructura del catálogo WDS
fields = [
    ("2000_Coordinates", (0, 10)),
    ("Discoverer_Number", (10, 17)),
    ("Components", (17, 22)),
    ("Date_First", (23, 27)),
    ("Date_Last", (28, 32)),
    ("Num_Obs", (33, 37)),
    ("PA_First", (38, 41)),
    ("PA_Last", (42, 45)),
    ("Sep_First", (46, 51)),
    ("Sep_Last", (52, 57)),
    ("Mag1", (58, 63)),
    ("Mag2", (64, 69)),
    ("Spectral_Type", (70, 79)),
    ("PM_RA_Primary", (80, 84)),
    ("PM_Dec_Primary", (84, 88)),
    ("PM_RA_Secondary", (89, 93)),
    ("PM_Dec_Secondary", (93, 97)),
    ("Durchmusterung", (98, 106)),
    ("Notes", (107, 111)),
    ("Precise_Coordinates", (112, 130)),
]

# Leer el archivo TXT y escribir CSV
with open(input_file, "r", encoding="utf-8") as txtfile, \
     open(output_file, "w", newline="", encoding="utf-8") as csvfile:

    writer = csv.writer(csvfile)
    # Escribir encabezados
    writer.writerow([f[0] for f in fields])

    # Procesar línea por línea
    for line in txtfile:
        # Ignorar líneas vacías
        if not line.strip():
            continue
        # Extraer campos según posiciones
        row = [line[start:end].strip() for _, (start, end) in fields]
        writer.writerow(row)

print(f"Conversión completada ✅ Archivo generado: {output_file}")
