import pandas as pd
import os
from datetime import datetime

print("="*70)
print("  COMBINAR DATASETS DE MULTIPLES DIAS")
print("="*70)

archivos_dias = [
    "captura_red_dia1.csv",
    "captura_red_dia2.csv",
    "captura_red_dia3.csv"
]

print("\n[1/2] Verificando archivos disponibles...")

archivos_encontrados = []
for archivo in archivos_dias:
    if os.path.exists(archivo):
        registros = sum(1 for _ in open(archivo, 'r', encoding='utf-8')) - 1
        tamano_mb = os.path.getsize(archivo) / 1024 / 1024
        print(f"  [OK] {archivo:30s} - {registros:,} registros ({tamano_mb:.2f} MB)")
        archivos_encontrados.append(archivo)
    else:
        print(f"  [X] {archivo:30s} - NO ENCONTRADO")

if len(archivos_encontrados) < 2:
    print("\n[ERROR] Se necesitan al menos 2 archivos CSV para combinar")
    print("Por favor, captura datos de multiples dias primero")
    exit(1)

print(f"\n[2/2] Combinando {len(archivos_encontrados)} archivos...")

dataframes = []
for idx, archivo in enumerate(archivos_encontrados, 1):
    print(f"\n  [{idx}/{len(archivos_encontrados)}] Cargando {archivo}...")
    df = pd.read_csv(archivo)
    
    if 'Timestamp' in df.columns:
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    
    df['Dia_Captura'] = idx
    df['Archivo_Origen'] = archivo
    
    dataframes.append(df)
    print(f"      Cargados: {len(df):,} registros")

df_combinado = pd.concat(dataframes, ignore_index=True)

print(f"\n[OK] Datos combinados exitosamente")
print(f"    Total de registros: {len(df_combinado):,}")

df_combinado = df_combinado.sort_values('Timestamp')

archivo_salida = "captura_red_completa.csv"
df_combinado.to_csv(archivo_salida, index=False, encoding='utf-8')

print(f"\n[OK] Archivo combinado guardado: {archivo_salida}")

print("\n" + "="*70)
print("  ESTADISTICAS DEL DATASET COMBINADO")
print("="*70)

print(f"\nTotal de registros: {len(df_combinado):,}")
print(f"Periodo de captura: {df_combinado['Timestamp'].min()} a {df_combinado['Timestamp'].max()}")
print(f"\nRegistros por dia:")
for dia in sorted(df_combinado['Dia_Captura'].unique()):
    registros_dia = len(df_combinado[df_combinado['Dia_Captura'] == dia])
    print(f"  Dia {dia}: {registros_dia:,} registros")

print(f"\nProtocolos:")
print(df_combinado['Protocolo'].value_counts())

print(f"\nIPs unicas (origen): {df_combinado['IP Origen'].nunique()}")
print(f"IPs unicas (destino): {df_combinado['IP Destino'].nunique()}")

volumen_total = df_combinado['Longitud'].sum() / 1024 / 1024 / 1024
print(f"\nVolumen total de datos: {volumen_total:.2f} GB")

print("\n" + "="*70)
print("COMBINACION COMPLETADA!")
print("="*70)

print("\nAhora puedes ejecutar los analisis sobre el archivo combinado:")
print("  - Modifica los scripts de analisis para usar 'captura_red_completa.csv'")
print("  - O ejecuta los analisis sobre cada dia individualmente")
print("\n" + "="*70 + "\n")
