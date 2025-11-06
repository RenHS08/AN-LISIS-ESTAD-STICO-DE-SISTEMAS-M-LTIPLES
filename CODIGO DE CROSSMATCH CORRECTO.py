import pandas as pd
import re
import time
from astroquery.gaia import Gaia
from astropy.coordinates import SkyCoord
import astropy.units as u
from pathlib import Path  

def load_wds_catalog(filename):
  
    print(f"WDS: {filename}") #visualizar
    try:
        df = pd.read_csv(filename)
    except FileNotFoundError:
        print(f"Error : No se encontró el archivo CSV en la ruta:") 
        print(f"{filename}")
        return pd.DataFrame(columns=["RA_deg", "Dec_deg"])

    if "Precise_Coordinates" not in df.columns:
        print("Error : No se encontró la columna en el CSV.")
        return pd.DataFrame(columns=["RA_deg", "Dec_deg"])

    # para guardar en lugar de columnas como antes, usando regex
    # ejemplo: 000006.64+752859.8
    # (RA H) \d{2} 00
    #  (RA M) \d{2}  00
    # (RA S) \d{2}\.\d{2} 06.64
    # (Dec D) [+-]\d{2} +75
    # (Dec M) \d{2} 28
    # (Dec S) \d{2}\.\d 59.8
    pattern = r"(\d{2})(\d{2})(\d{2}\.\d{2})\s*([+-]\d{2})(\d{2})(\d{2}\.\d)"

    coords_str = df["Precise_Coordinates"].astype(str)
    extracted_parts = coords_str.str.extract(pattern)
    extracted_parts.columns = ['ra_h', 'ra_m', 'ra_s', 'dec_d', 'dec_m', 'dec_s']

    # eiminar filas donde no encontró nada
    valid_parts = extracted_parts.dropna()
    df_filtered = df.loc[valid_parts.index].copy()

    if len(df_filtered) == 0:
        print("Error")
        return pd.DataFrame(columns=["RA_deg", "Dec_deg"])

 # coordenadas legibles
    ra_strings = valid_parts['ra_h'] + 'h' + valid_parts['ra_m'] + 'm' + valid_parts['ra_s'] + 's'
    dec_strings = valid_parts['dec_d'] + 'd' + valid_parts['dec_m'] + 'm' + valid_parts['dec_s'] + 's'

    # conversión en grados con skycoord
    try:
        sky_coords = SkyCoord(
            ra=ra_strings,
            dec=dec_strings
           
        )
        
        df_filtered["RA_deg"] = sky_coords.ra.deg
        df_filtered["Dec_deg"] = sky_coords.dec.deg

    except Exception as e:
        print(f"Error en: {e}")
        return pd.DataFrame(columns=["RA_deg", "Dec_deg"])

    df_filtered = df_filtered.reset_index(drop=True)
    print(f"Total de objetos: {len(df_filtered)}") # visualizar 
    return df_filtered

#CONSULTA DE GAIA 
def query_gaia_near(ra_deg, dec_deg, radius_deg=0.0005555556):
 #radio de 2 arcsec 
    query = f"""
    SELECT TOP 1
        source_id, ra, dec, parallax, parallax_error,
        phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag,
        DISTANCE(POINT('ICRS', ra, dec),
                 POINT('ICRS', {ra_deg}, {dec_deg})) AS dist
    FROM gaiadr3.gaia_source
    WHERE 1=CONTAINS(
        POINT('ICRS', ra, dec),
        CIRCLE('ICRS', {ra_deg}, {dec_deg}, {radius_deg})
    )
    ORDER BY dist ASC
    """
    job = Gaia.launch_job(query)
    result = job.get_results()
    return result


if __name__ == "__main__":
    
    # SCRIPT_DIR será C:\Users\laura\Downloads
    #SCRIPT_DIR = Path(__file__).resolve().parent
    
    #wds_file_path = SCRIPT_DIR / "wds_catalog.csv"
    wds_file_path = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\wds_full_output1.csv" 
    #output_file_path = SCRIPT_DIR / "WDS_GAIA_crossmatch.csv"
    output_file_path = r"C:\Users\laura\Downloads\ASTRO DR CARLOS\PROGRAMAS\ARCHIVOS TXT\DATOS\WDS_GAIA_crossmatch1.csv"

    df_wds = load_wds_catalog(wds_file_path)

    if df_wds.empty:
        print("\nEl  WDS está vacío. No se puede realizar crossmatch.")
        exit() 
        
    results = [] #df vacio para guardar los resultados del crossmatch

   
    print("\n prueba")
    ra_test, dec_test = df_wds.loc[0, ["RA_deg", "Dec_deg"]]
    print(f"Consulta: RA={ra_test:.6f}, Dec={dec_test:.6f}")
    
    try:
        test_result = query_gaia_near(ra_test, dec_test)
        print(test_result)
    except Exception as e:
        print(f"Error en: {e}")
        exit()

    continuar = input("\n continuar (s/n): ").strip().lower()
    if continuar != "s":
        print("bye")
        exit()

    print("\nIniciando crossmatch")
    for idx, row in df_wds.iterrows():
        ra, dec = row["RA_deg"], row["Dec_deg"]
        try:
            r = query_gaia_near(ra, dec)
            if len(r) > 0:
                g = r[0]
                results.append({
                    "WDS_Index": idx,
                    "WDS_RA": ra,
                    "WDS_Dec": dec,
                    "GAIA_SourceID": g["source_id"],
                    "GAIA_RA": g["ra"],
                    "GAIA_Dec": g["dec"],
                    "Parallax": g["parallax"],
                    "Parallax_Error": g["parallax_error"],
                    "Gmag": g["phot_g_mean_mag"],
                    "BPmag": g["phot_bp_mean_mag"],
                    "RPmag": g["phot_rp_mean_mag"],
                    "Dist_arcsec": g["dist"] * 3600  # convertir grados a arcsec
                })
                print(f"[{idx+1}/{len(df_wds)}] Coincidencia encontrada.")
            else: #visualizar avance
                print(f"[{idx+1}/{len(df_wds)}] Sin coincidencias.")
        except Exception as e:
            print(f"[{idx+1}/{len(df_wds)}] Error: {e}")
        time.sleep(1.5)   

    
    if results:
        df_results = pd.DataFrame(results)
        df_results.to_csv(output_file_path, index=False)
        print(f"\n Resultados guardados en '{output_file_path}'")
    else:
        print("\n No se encontraron coincidencias.")