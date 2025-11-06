import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
from pathlib import Path
from astropy.coordinates import SkyCoord
import astropy.units as u

def load_wds_catalog(filename):
   
    try:
        df = pd.read_csv(filename)
    except FileNotFoundError:
        print(f"Error")
        print(f"{filename}")
        return pd.DataFrame() 

    if "Precise_Coordinates" not in df.columns:
        print("Error ")
        return pd.DataFrame()

    pattern = r"(\d{2})(\d{2})(\d{2}\.\d{2})\s*([+-]\d{2})(\d{2})(\d{2}\.\d)"

    coords_str = df["Precise_Coordinates"].astype(str)
    extracted_parts = coords_str.str.extract(pattern)
    extracted_parts.columns = ['ra_h', 'ra_m', 'ra_s', 'dec_d', 'dec_m', 'dec_s']

    valid_parts = extracted_parts.dropna()
    df_filtered = df.loc[valid_parts.index].copy()

    if len(df_filtered) == 0:
        print("Error")
        return pd.DataFrame()

    ra_strings = valid_parts['ra_h'] + 'h' + valid_parts['ra_m'] + 'm' + valid_parts['ra_s'] + 's'
    dec_strings = valid_parts['dec_d'] + 'd' + valid_parts['dec_m'] + 'm' + valid_parts['dec_s'] + 's'

    try:
        sky_coords = SkyCoord(
            ra=ra_strings,
            dec=dec_strings
        )
        
      
        df_filtered["RA_deg"] = sky_coords.ra.deg
        df_filtered["Dec_deg"] = sky_coords.dec.deg

    except Exception as e:
        return pd.DataFrame()

    df_filtered = df_filtered.reset_index(drop=True)
    return df_filtered


def plot_angular_separation(rho_data, save_path):

    # Histograma de Separaciones Angulares (rho).

    if rho_data.empty:
        print("Advertencia")
        return

    print("Generando histograma de Separación Angular (rho)")
    plt.figure(figsize=(10, 6))
    
    use_log_scale = (rho_data.max() / rho_data.min()) > 100
    
    if use_log_scale:
        bins = np.logspace(np.log10(rho_data.min()), np.log10(rho_data.max()), 50)
        scale = 'log'
    else:
        bins = 50
        scale = 'linear'
        
    sns.histplot(rho_data, bins=bins, kde=False, color='C0', alpha=0.7)
    plt.xscale(scale)
    
    plt.title('Histograma de Separación Angular (ρ)', fontsize=16)
    plt.xlabel('Separación (arcsec) [Escala ' + scale + ']', fontsize=12)
    plt.ylabel('Frecuencia', fontsize=12)
    plt.savefig(save_path)
    plt.close()

def plot_projected_separation(sep_data, save_path):
    # Histograma de Separaciones Proyectadas (AU).

    if sep_data.empty:
        return
        
    print("Generando histograma de Separación Proyectada (AU)")
    plt.figure(figsize=(10, 6))
    
    # Aplicar binning logarítmico y escala log
    bins = np.logspace(np.log10(sep_data.min()), np.log10(sep_data.max()), 50)
    sns.histplot(sep_data, bins=bins, kde=False, color='C2', alpha=0.7)
    plt.xscale('log')
    
    plt.title('Histograma de Separación Proyectada', fontsize=16)
    plt.xlabel('Separación Proyectada (AU) [Escala Log]', fontsize=12)
    plt.ylabel('Frecuencia', fontsize=12)
    plt.savefig(save_path)
    plt.close()

def plot_delta_mag(dmag_data, save_path):
    
   # Histograma de Diferencia de Magnitud (Delta-mag).
   
    if dmag_data.empty:
        return

    print("Generando histograma de Delta Mag")
    plt.figure(figsize=(10, 6))
    
    sns.histplot(dmag_data, bins=50, kde=True, color='C3', alpha=0.7)
    plt.title(r'Histograma de Diferencia de Magnitud ($\Delta$mag)', fontsize=16)
    plt.xlabel(r'$\Delta$mag = |Mag1 - Mag2|', fontsize=12)
    plt.ylabel(r'Frecuencia', fontsize=12)
    plt.savefig(save_path)
    plt.close()

def plot_parallax_distance(df_plot, save_path):
    
    #Distribución de Paralajes y Distancias (usando density=True).
    
    if df_plot.empty:
        return

    print("Generando distribuciones de Paralaje y Distancia")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Gráfico de Paralaje
    sns.histplot(df_plot['Parallax'], bins=50, kde=True, stat="density", color='C4', ax=ax1)
    ax1.set_title('Distribución de Paralaje (Gaia)', fontsize=14)
    ax1.set_xlabel('Paralaje (mas)', fontsize=12)
    ax1.set_ylabel('Densidad', fontsize=12)
    
    # Gráfico de Distancia

    sns.histplot(df_plot['distance_pc'], bins=50, kde=True, stat="density", color='C5', ax=ax2)
    ax2.set_title('Distribución de Distancia', fontsize=14)
    ax2.set_xlabel('Distancia (pc)', fontsize=12)
    ax2.set_ylabel('Densidad', fontsize=12)
    
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

def plot_uncertainties(df_plot, save_path):
    
    #Histogramas de las incertidumbres calculadas.
  
    if df_plot.empty:
        return

    print("Generando histogramas de Incertidumbres")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Histograma de Incertidumbre de Distancia
    sns.histplot(df_plot['distance_error_pc'], bins=50, kde=False, stat="density", color='C8', ax=ax1)
    ax1.set_title(r'Incertidumbre de Distancia ($\sigma_d$)', fontsize=14)
    ax1.set_xlabel(r'Error de Distancia (pc)', fontsize=12)
    ax1.set_ylabel(r'Densidad', fontsize=12)
    ax1.set_yscale(r'log') # Error 
    
    # Histograma de Incertidumbre de Separación Proyectada
    sns.histplot(df_plot['sep_proj_au_error'], bins=50, kde=False, stat="density", color='C9', ax=ax2)
    ax2.set_title(r'Incertidumbre de Separación Proyectada ($\sigma_{sep}$)', fontsize=14)
    ax2.set_xlabel('Error de Separación (AU)', fontsize=12)
    ax2.set_ylabel('Densidad', fontsize=12)
    ax2.set_yscale('log') 
    
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()


if __name__ == "__main__":
    
   
    base_dir = Path(r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS")
    
    wds_file_path = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds_catalog.csv"
    gaia_file_path = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\WDS_GAIA_crossmatch.csv"

    output_data_path = base_dir / "WDS_GAIA_ANALYSIS_DATA.csv"
    plot_rho_path = base_dir / "hist_angular_separation.png"
    plot_sep_proj_path = base_dir / "hist_projected_separation.png"
    plot_dmag_path = base_dir / "hist_delta_mag.png"
    plot_dist_path = base_dir / "hist_parallax_distance.png"
    plot_uncert_path = base_dir / "hist_uncertainties.png"

    sns.set_theme(style="whitegrid")
    
    
    df_wds_processed = load_wds_catalog(wds_file_path)
    
    if df_wds_processed.empty:
        print("Error")
        exit()
        
    try:
        df_gaia_match = pd.read_csv(gaia_file_path)
        print(f"Datos de Gaia cpincidentes: {len(df_gaia_match)} ")
    except FileNotFoundError:
        print(f"Error")
        print(f"{gaia_file_path}")
        exit()
        
    df_merged = df_wds_processed.merge(
        df_gaia_match,
        left_index=True,
        right_on="WDS_Index",
        suffixes=('_WDS', '_GAIA') 
    )
    
    print(f"Total de datos pares fusionados WDS-Gaia: {len(df_merged)}")

    
    
    df_merged['Sep_Last'] = pd.to_numeric(df_merged['Sep_Last'], errors='coerce')
    df_merged['Mag1'] = pd.to_numeric(df_merged['Mag1'], errors='coerce')
    df_merged['Mag2'] = pd.to_numeric(df_merged['Mag2'], errors='coerce')
  
    df_merged['Parallax'] = pd.to_numeric(df_merged['Parallax'], errors='coerce')
    df_merged['Parallax_Error'] = pd.to_numeric(df_merged['Parallax_Error'], errors='coerce')
    df_merged['delta_mag'] = (df_merged['Mag1'] - df_merged['Mag2']).abs()
    
    # Filtrar paralajes malos (negativos, nulos o faltantes)
    initial_count = len(df_merged)
    df_merged = df_merged[(df_merged['Parallax'].notna()) & (df_merged['Parallax'] > 0)]
    print(f"Filtrados {initial_count - len(df_merged)} pares por paralaje nulo o negativo.")
    
    # calc distancia e incertidumbre 
    # distance_pc = 1000 / parallax (mas)
    df_merged['distance_pc'] = 1000.0 / df_merged['Parallax']
    
    # Propagación de error: (sigma_d / d) = (sigma_p / p)
    # => sigma_d = (sigma_p / p) * d
    df_merged['distance_error_pc'] = (df_merged['Parallax_Error'].abs() / df_merged['Parallax']) * df_merged['distance_pc']
    
    # calcular separación proyectada e Incertidumbre 
    # sep_proj (AU) = sep_angular (arcsec) * distance (pc)
    df_merged['sep_proj_au'] = df_merged['Sep_Last'] * df_merged['distance_pc']
    
    # Propagación de error: sigma_sep_proj = rho * sigma_d (asumiendo sigma_rho despreciable)
    df_merged['sep_proj_au_error'] = df_merged['Sep_Last'] * df_merged['distance_error_pc']
    
    analysis_columns = ['Sep_Last', 'delta_mag', 'distance_pc', 'sep_proj_au', 'distance_error_pc', 'sep_proj_au_error']
    initial_count = len(df_merged)
    df_final = df_merged.dropna(subset=analysis_columns).copy()
    print(f"Total de pares listos: {len(df_final)}")
    
    try:
        df_final.to_csv(output_data_path, index=False)
        print(f"\nDatos guardados en:\n{output_data_path}")
    except Exception as e:
        print(f"Error al guardar: {e}")

    if df_final.empty:
        print("\n No se pueden generar gráficos.")
        exit()
        
    
    try:
        #Histograma de Separación Angular (rho)
        plot_angular_separation(df_final['Sep_Last'], plot_rho_path)
        
        #Histograma de Separación Proyectada (AU)
        plot_projected_separation(df_final['sep_proj_au'], plot_sep_proj_path)
        
        #Histograma de Delta-mag
        plot_delta_mag(df_final['delta_mag'], plot_dmag_path)
        
        #Distribución de Paralaje / Distancia
        plot_parallax_distance(df_final, plot_dist_path)
        
        #Histogramas de Incertidumbres
        plot_uncertainties(df_final, plot_uncert_path)
        
    except Exception as e:
        print(f" error en los graficos ")

    print(f"Datos: {output_data_path.name}")
    print(f"Gráfico (Rho): {plot_rho_path.name}")
    print(f"Gráfico (Sep AU): {plot_sep_proj_path.name}")
    print(f"Gráfico (dMag): {plot_dmag_path.name}")
    print(f"Gráfico (Dist): {plot_dist_path.name}")
    print(f"Gráfico (Error): {plot_uncert_path.name}")