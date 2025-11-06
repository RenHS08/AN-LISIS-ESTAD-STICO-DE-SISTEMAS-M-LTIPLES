
# Paso 1: Importar las librerías necesarias
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

def dividir_pm(valor):

    if not isinstance(valor, str) or len(valor) < 8:
        # Si el dato no es un texto válido o es muy corto, devuelve valores nulos
        return np.nan, np.nan

    try:
      
        pm_ra_str = valor[0:4]  # Primeros 4 caracteres
        pm_dec_str = valor[4:8]  # Siguientes 4 caracteres
        
        pm_ra_num = float(pm_ra_str)
        pm_dec_num = float(pm_dec_str)
        
        return pm_ra_num, pm_dec_num
    except (ValueError, IndexError): #por si falla
        return np.nan, np.nan


print("PCA")

nombre_archivo = 'C:\\Users\\laura\\Downloads\\ASTRO DR CARLOS\\PROGRAMAS\\ARCHIVOS TXT\\DATOS\\copywds1.txt' 

try:
    col_specs = [
        (34, 38),   # Num Obs 
        (53, 58),   # Last Rho
        (58, 63),   # MagP
        (64, 70),   # MagS
        (80, 89),   # PM 
    ]
    col_names = [
        'Num_Obs', 'Last_Rho', 'Mag_Primary', 'Mag_Secondary', 'PM_Combined'
    ]
    
    df_wds = pd.read_fwf(nombre_archivo, colspecs=col_specs, names=col_names, dtype=str)
    print(f"\nArchivo '{nombre_archivo}' funciona.")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{nombre_archivo}'.")
    exit()

# Limpieza de datos 
print("Limpiando y preparando los datos...")
df_seleccion = df_wds.copy()

# serie de tuplas (pm_ra, pm_dec)
resultados_pm = df_seleccion['PM_Combined'].apply(dividir_pm)

# Creamos las dos nuevas columnas a partir de las tuplas
df_seleccion[['PM_RA', 'PM_DEC']] = pd.DataFrame(resultados_pm.tolist(), index=df_seleccion.index)


columnas_numericas = ['Num_Obs', 'Last_Rho', 'Mag_Primary', 'Mag_Secondary']
for col in columnas_numericas:
    df_seleccion[col] = pd.to_numeric(df_seleccion[col], errors='coerce')

#dif magnitud 
df_seleccion['Mag_Diff'] = df_seleccion['Mag_Secondary'] - df_seleccion['Mag_Primary']

# Eliminamos las columnas de texto que ya no necesitamos
df_analisis = df_seleccion.drop(columns=['PM_Combined'])

# Eliminamos cualquier fila con datos faltantes
print(f"Número de sistemas antes de limpiar datos inválidos: {len(df_analisis)}")
df_analisis.dropna(inplace=True)
print(f"Número de sistemas válidos para el análisis: {len(df_analisis)}")

if df_analisis.empty:
    print("\nError: No quedaron datos válidos.")
    exit()

# Estandarización de los datos y aplicación de PCA
print("Aplicando PCA")
features = df_analisis.values
scaler = StandardScaler()
datos_escalados = scaler.fit_transform(features)
pca = PCA(n_components=2)
componentes_principales = pca.fit_transform(datos_escalados)
df_pca = pd.DataFrame(data=componentes_principales, columns=['PC1', 'PC2'])
print(f"\nVarianza total explicada: {sum(pca.explained_variance_ratio_) * 100:.2f}%")


#paso 
print("Generando visualizaciones...")

# Gráfico 1: Dispersión de los sistemas
plt.style.use('seaborn-v0_8-whitegrid')
plt.figure(figsize=(10, 8))
scatter = plt.scatter(df_pca['PC1'], df_pca['PC2'], c=df_analisis['Mag_Diff'], cmap='viridis', alpha=0.7, s=15)
plt.colorbar(scatter, label='Diferencia de Magnitud')
plt.title('Análisis PCA de Sistemas Estelares', fontsize=16)
plt.xlabel('Componente Principal 1', fontsize=12)
plt.ylabel('Componente Principal 2', fontsize=12)
plt.show()

# Gráfico 2: Histogramas de los componentes
df_pca.hist(bins=30, figsize=(14, 6), layout=(1, 2))
plt.suptitle('Distribución de los Componentes Principales', fontsize=16, y=1.02)
plt.show()

# Gráfico 3: Mapa de calor de las cargas (interpretación)
df_cargas = pd.DataFrame(pca.components_, columns=df_analisis.columns, index=['PC1', 'PC2'])
plt.figure(figsize=(12, 5))
sns.heatmap(df_cargas, annot=True, cmap='viridis', fmt='.2f')
plt.title('Importancia de las Variables en cada Componente Principal', fontsize=16)
plt.show()

print("\nAnálisis completado.") 