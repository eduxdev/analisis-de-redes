import pandas as pd
import os
from datetime import datetime

print("="*70)
print("  GENERADOR DE REPORTE EJECUTIVO")
print("="*70)

archivo_csv = "captura_red_dia1.csv"

if not os.path.exists(archivo_csv):
    print(f"\n[ERROR] No se encontró el archivo: {archivo_csv}")
    exit(1)

df = pd.read_csv(archivo_csv)

if 'Timestamp' in df.columns:
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])

reporte = []

reporte.append("="*80)
reporte.append(" " * 20 + "REPORTE DE ANÁLISIS DE TRÁFICO DE RED")
reporte.append(" " * 25 + "Ingeniería en Sistemas")
reporte.append("="*80)
reporte.append("")

reporte.append("📅 INFORMACIÓN GENERAL")
reporte.append("-" * 80)
reporte.append(f"Fecha de generación: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
reporte.append(f"Archivo analizado: {archivo_csv}")
reporte.append(f"Total de registros: {len(df):,}")

if 'Timestamp' in df.columns:
    reporte.append(f"Período de captura: {df['Timestamp'].min()} a {df['Timestamp'].max()}")
    duracion = df['Timestamp'].max() - df['Timestamp'].min()
    reporte.append(f"Duración de la captura: {duracion}")

reporte.append("")

reporte.append("📊 MÉTRICAS PRINCIPALES")
reporte.append("-" * 80)

total_bytes = df['Longitud'].sum()
reporte.append(f"Volumen total de datos: {total_bytes/1024/1024:.2f} MB ({total_bytes/1024/1024/1024:.3f} GB)")
reporte.append(f"Tamaño promedio de paquete: {df['Longitud'].mean():.2f} bytes")
reporte.append(f"Tamaño mínimo de paquete: {df['Longitud'].min()} bytes")
reporte.append(f"Tamaño máximo de paquete: {df['Longitud'].max()} bytes")

reporte.append("")

reporte.append("🔌 DISTRIBUCIÓN DE PROTOCOLOS")
reporte.append("-" * 80)
protocolos = df['Protocolo'].value_counts()
for protocolo, cantidad in protocolos.items():
    porcentaje = (cantidad / len(df)) * 100
    reporte.append(f"{protocolo:10s}: {cantidad:8,} paquetes ({porcentaje:5.2f}%)")

reporte.append("")

reporte.append("🌐 DIRECCIONES IP MÁS ACTIVAS")
reporte.append("-" * 80)

reporte.append("\nTop 10 IPs de Origen:")
top_origen = df['IP Origen'].value_counts().head(10)
for idx, (ip, cantidad) in enumerate(top_origen.items(), 1):
    porcentaje = (cantidad / len(df)) * 100
    reporte.append(f"  {idx:2d}. {ip:40s} - {cantidad:6,} paquetes ({porcentaje:5.2f}%)")

reporte.append("\nTop 10 IPs de Destino:")
top_destino = df['IP Destino'].value_counts().head(10)
for idx, (ip, cantidad) in enumerate(top_destino.items(), 1):
    porcentaje = (cantidad / len(df)) * 100
    reporte.append(f"  {idx:2d}. {ip:40s} - {cantidad:6,} paquetes ({porcentaje:5.2f}%)")

reporte.append("")

reporte.append("🚪 PUERTOS MÁS UTILIZADOS")
reporte.append("-" * 80)

puertos_conocidos = {
    80: 'HTTP',
    443: 'HTTPS',
    53: 'DNS',
    22: 'SSH',
    21: 'FTP',
    25: 'SMTP',
    3389: 'RDP',
    8080: 'HTTP-Alt',
    3306: 'MySQL',
    5432: 'PostgreSQL'
}

reporte.append("\nTop 15 Puertos de Destino:")
top_puertos = df['Puerto Destino'].value_counts().head(15)
for idx, (puerto, cantidad) in enumerate(top_puertos.items(), 1):
    porcentaje = (cantidad / len(df)) * 100
    nombre_servicio = puertos_conocidos.get(puerto, 'Desconocido')
    reporte.append(f"  {idx:2d}. Puerto {puerto:5d} ({nombre_servicio:15s}) - {cantidad:6,} paquetes ({porcentaje:5.2f}%)")

reporte.append("")

if 'Timestamp' in df.columns:
    df['Hora'] = df['Timestamp'].dt.hour
    
    reporte.append("⏰ ANÁLISIS TEMPORAL")
    reporte.append("-" * 80)
    
    trafico_hora = df.groupby('Hora').size()
    hora_pico = trafico_hora.idxmax()
    paquetes_hora_pico = trafico_hora.max()
    
    reporte.append(f"\nHora pico de tráfico: {hora_pico:02d}:00 - {hora_pico+1:02d}:00")
    reporte.append(f"Paquetes en hora pico: {paquetes_hora_pico:,}")
    
    reporte.append("\nTráfico por hora del día:")
    for hora in range(24):
        if hora in trafico_hora.index:
            cantidad = trafico_hora[hora]
            porcentaje = (cantidad / len(df)) * 100
            barra = '█' * int(porcentaje / 2)
            reporte.append(f"  {hora:02d}:00 - {hora+1:02d}:00 │ {barra:50s} {cantidad:6,} ({porcentaje:5.2f}%)")

reporte.append("")

if 'Equipo Local' in df.columns:
    reporte.append("💻 CLASIFICACIÓN DE TRÁFICO")
    reporte.append("-" * 80)
    tipos_equipo = df['Equipo Local'].value_counts()
    for tipo, cantidad in tipos_equipo.items():
        porcentaje = (cantidad / len(df)) * 100
        reporte.append(f"{tipo:10s}: {cantidad:8,} paquetes ({porcentaje:5.2f}%)")
    
    reporte.append("")

reporte.append("🎯 INSIGHTS Y CONCLUSIONES")
reporte.append("-" * 80)

protocolo_principal = df['Protocolo'].value_counts().index[0]
puerto_principal = df['Puerto Destino'].value_counts().index[0]
ip_mas_activa = df['IP Origen'].value_counts().index[0]

reporte.append(f"\n• El protocolo dominante es {protocolo_principal}")
reporte.append(f"• El puerto más utilizado es {puerto_principal} ({puertos_conocidos.get(puerto_principal, 'Desconocido')})")
reporte.append(f"• La IP más activa es {ip_mas_activa}")

if 'Timestamp' in df.columns:
    reporte.append(f"• El pico de tráfico ocurre entre las {hora_pico:02d}:00 y {hora_pico+1:02d}:00")

paquetes_grandes = len(df[df['Longitud'] > 1000])
porcentaje_grandes = (paquetes_grandes / len(df)) * 100
reporte.append(f"• {paquetes_grandes:,} paquetes ({porcentaje_grandes:.2f}%) son mayores a 1KB")

ips_unicas_origen = df['IP Origen'].nunique()
ips_unicas_destino = df['IP Destino'].nunique()
reporte.append(f"• Se detectaron {ips_unicas_origen} IPs únicas de origen")
reporte.append(f"• Se comunicó con {ips_unicas_destino} IPs únicas de destino")

reporte.append("")

archivos_graficos = [
    "visualizacion_completa.png",
    "heatmap_actividad.png",
    "knn_matriz_confusion.png",
    "kmeans_clusters.png",
    "analisis_predictivo.png"
]

archivos_existentes = [f for f in archivos_graficos if os.path.exists(f)]

if archivos_existentes:
    reporte.append("📁 ARCHIVOS GENERADOS")
    reporte.append("-" * 80)
    for archivo in archivos_existentes:
        reporte.append(f"  ✓ {archivo}")
    reporte.append("")

reporte.append("="*80)
reporte.append(" " * 25 + "FIN DEL REPORTE")
reporte.append("="*80)

texto_reporte = "\n".join(reporte)

print(texto_reporte)

archivo_reporte = f"REPORTE_ANALISIS_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
with open(archivo_reporte, 'w', encoding='utf-8') as f:
    f.write(texto_reporte)

print(f"\n[✓] Reporte guardado en: {archivo_reporte}\n")
