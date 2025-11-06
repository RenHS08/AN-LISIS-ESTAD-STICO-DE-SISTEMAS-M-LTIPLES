import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# UMAP: Para la reducción de dimensionalidad
import umap

#  para normalizar los datos antes de UMAP (como en pca)
from sklearn.preprocessing import StandardScaler


def plot_umap_embedding(df_plot, hue_column, title, save_path):
  
    #grafico de dispersión 
    print(f"Generando gráfico UMAP: {hue_column}...")
    
    plt.figure(figsize=(12, 10))
    
    # 'hue' para colorear los puntos según una característica física
    # 's=10' hace los puntos más pequeños, 'alpha=0.6' añade transparencia
    sns.scatterplot(
        data=df_plot,
        x='umap_x',
        y='umap_y',
        hue=hue_column,
        s=10,
        alpha=0.6,
        palette='viridis' 
    )
    
    plt.title(title, fontsize=16)
    plt.xlabel('Componente UMAP 1', fontsize=12)
    plt.ylabel('Componente UMAP 2', fontsize=12)
    plt.legend(title=hue_column)
    plt.grid(False)
    
    plt.savefig(save_path)
    print(f"Gráfico UMAP guardado en: {save_path.name}")
    plt.close()

if __name__ == "__main__":
    
    base_dir = Path(r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS")
    analysis_data_file = base_dir / "WDS_GAIA_ANALYSIS_DATA.csv"
    
   
    umap_plot_path = base_dir / "UMAP_cluster_analysis.png"

    print("umap")

   
    try:
        df = pd.read_csv(analysis_data_file)
        print(f"Datos: {len(df)} ")
    except FileNotFoundError:
        print(f"Error : No se encontró el archivo")
        print(f"{analysis_data_file}")
        exit()

    # convertir columnas de fotometría a numérico 
    # 'errors='coerce'' para convertir cualquier texto inválido en NaN.
    
    print("Convirtiendo")
    
    if 'Gmag' in df.columns:
        df['Gmag'] = pd.to_numeric(df['Gmag'], errors='coerce')
    if 'BPmag' in df.columns:
        df['BPmag'] = pd.to_numeric(df['BPmag'], errors='coerce')
    if 'RPmag' in df.columns:
        df['RPmag'] = pd.to_numeric(df['RPmag'], errors='coerce')
    # === FIN DE LÍNEAS NUEVAS ===


    # incluimos BPmag y RPmag de Gaia (si están en su CSV de crossmatch)

    if 'Gmag' not in df.columns:
        features = [
            'Sep_Last',           # Separación (WDS)
            'delta_mag',          # Diferencia de magnitud (WDS)
            'distance_pc',        # Distancia (Gaia)
            'Mag1',               # Magnitud (WDS)
            'distance_error_pc'   # Incertidumbre (Cálculo)
        ]
    else:
         features = [
            'Sep_Last',           # Separación (WDS)
            'delta_mag',          # Diferencia de magnitud (WDS)
            'distance_pc',        # Distancia (Gaia)
            'Gmag',               # Magnitud Absoluta (Gaia)
            'BPmag',              # Color (Gaia)
            'RPmag',              # Color (Gaia)
            'distance_error_pc'   # Incertidumbre (Cálculo)
        ]
         df['bp_rp_color'] = df['BPmag'] - df['RPmag']
         features.extend(['bp_rp_color']) # añadir color a las características

    print(f"Usando {len(features)} características para UMAP: {features}")

    #limpieza de datos
    df_clean = df.dropna(subset=features).copy()
    print(f"Datos: {len(df_clean)} ")

    # transformación Logarítmica para aracterísticas que
    # que abarcan órdenes de magnitud (como distancia o separación)
    log_features = ['Sep_Last', 'distance_pc', 'distance_error_pc']
    for col in log_features:
        df_clean[f'log_{col}'] = np.log10(df_clean[col] + 1e-6) #evitar log 0

    features_scaled = [f'log_{col}' for col in log_features]
    features_scaled.extend([f for f in features if f not in log_features])
    
    print(f"Características: {features_scaled}")
    
   #normalizacion de datos
    data_to_scale = df_clean[features_scaled]
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(data_to_scale)


    print("Iniciand umap")
    
 
    # n_neighbors:  balance entre estructura local (grupos pequeños) y global (grupos grandes).
    # min_dist:  que tan "apretados" pueden estar los puntos en un clúster.
    # random_state: Asegura que obtenga el mismo gráfico cada vez que ejecute el script 
    
    reducer = umap.UMAP(
        n_neighbors=25,  
        min_dist=0.1,    
        n_components=2,  # Queremos una salida 2D (x, y)
        random_state=42, 
        metric='euclidean'
    )
    
    embedding = reducer.fit_transform(scaled_data)
    

    df_plot = df_clean.copy()
    df_plot['umap_x'] = embedding[:, 0]
    df_plot['umap_y'] = embedding[:, 1]
    
    df_plot.to_csv(base_dir / "UMAP_final_data.csv", index=False)

    plot_umap_embedding(
        df_plot,
        hue_column='log_Sep_Last', 
        title='Proyección UMAP de Sistemas Binarios (Coloreado por log(Separación))',
        save_path=umap_plot_path
    )
    
    print("\n finalizado ")