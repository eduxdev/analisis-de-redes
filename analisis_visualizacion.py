import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Crear carpeta para graficos
carpeta_graficos = "graficos"
if not os.path.exists(carpeta_graficos):
    os.makedirs(carpeta_graficos)
    print(f"[+] Carpeta '{carpeta_graficos}' creada")

print("="*70)
print("  ANÁLISIS EXPLORATORIO Y VISUALIZACIÓN DE TRÁFICO")
print("="*70)

archivo_csv = "captura_red_completa.csv"
df = pd.read_csv(archivo_csv)

print(f"\n[+] Dataset cargado: {len(df):,} registros")

if len(df) < 1000:
    print("\n[⚠] ADVERTENCIA: Dataset pequeño detectado")
    print(f"    Tienes {len(df)} registros, se recomienda tener al menos 10,000")
    print("    Las visualizaciones pueden no ser representativas.\n")

df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df['Hora'] = df['Timestamp'].dt.hour
df['Minuto'] = df['Timestamp'].dt.minute
df['Segundo'] = df['Timestamp'].dt.second

print("\n" + "="*70)
print("  ESTADÍSTICAS DESCRIPTIVAS")
print("="*70)
print(df.describe())

print("\n[+] Distribución de protocolos:")
print(df['Protocolo'].value_counts())

print("\n[+] Distribución por tipo de equipo:")
print(df['Equipo Local'].value_counts())

fig = plt.figure(figsize=(16, 12))

plt.subplot(3, 3, 1)
df['Protocolo'].value_counts().plot(kind='bar', color=['#3498db', '#e74c3c', '#95a5a6'])
plt.title('Distribución de Protocolos', fontweight='bold')
plt.xlabel('Protocolo')
plt.ylabel('Cantidad de Paquetes')
plt.xticks(rotation=0)
plt.grid(axis='y', alpha=0.3)

plt.subplot(3, 3, 2)
trafico_por_hora = df.groupby('Hora').size()
plt.plot(trafico_por_hora.index, trafico_por_hora.values, 
         marker='o', linewidth=2, markersize=6, color='#2ecc71')
plt.title('Tráfico por Hora del Día', fontweight='bold')
plt.xlabel('Hora del Día')
plt.ylabel('Número de Paquetes')
plt.grid(True, alpha=0.3)
plt.xticks(range(0, 24, 2))

plt.subplot(3, 3, 3)
top_puertos = df['Puerto Destino'].value_counts().head(10)
plt.barh(range(len(top_puertos)), top_puertos.values, color='#9b59b6')
plt.yticks(range(len(top_puertos)), top_puertos.index)
plt.title('Top 10 Puertos de Destino', fontweight='bold')
plt.xlabel('Número de Paquetes')
plt.ylabel('Puerto')
plt.grid(axis='x', alpha=0.3)

plt.subplot(3, 3, 4)
plt.hist(df['Longitud'], bins=50, color='#e67e22', alpha=0.7, edgecolor='black')
plt.title('Distribución de Tamaños de Paquete', fontweight='bold')
plt.xlabel('Longitud del Paquete (bytes)')
plt.ylabel('Frecuencia')
plt.grid(axis='y', alpha=0.3)

plt.subplot(3, 3, 5)
top_ips_origen = df['IP Origen'].value_counts().head(10)
plt.barh(range(len(top_ips_origen)), top_ips_origen.values, color='#1abc9c')
plt.yticks(range(len(top_ips_origen)), 
          [ip[:15]+'...' if len(ip) > 15 else ip for ip in top_ips_origen.index])
plt.title('Top 10 IPs de Origen', fontweight='bold')
plt.xlabel('Número de Paquetes')
plt.grid(axis='x', alpha=0.3)

plt.subplot(3, 3, 6)
top_ips_destino = df['IP Destino'].value_counts().head(10)
plt.barh(range(len(top_ips_destino)), top_ips_destino.values, color='#e74c3c')
plt.yticks(range(len(top_ips_destino)), 
          [ip[:15]+'...' if len(ip) > 15 else ip for ip in top_ips_destino.index])
plt.title('Top 10 IPs de Destino', fontweight='bold')
plt.xlabel('Número de Paquetes')
plt.grid(axis='x', alpha=0.3)

plt.subplot(3, 3, 7)
df['Equipo Local'].value_counts().plot(kind='pie', autopct='%1.1f%%', 
                                        colors=['#3498db', '#e74c3c', '#95a5a6'])
plt.title('Distribución: Local vs Remoto', fontweight='bold')
plt.ylabel('')

plt.subplot(3, 3, 8)
bytes_por_hora = df.groupby('Hora')['Longitud'].sum() / 1024 / 1024
plt.bar(bytes_por_hora.index, bytes_por_hora.values, color='#f39c12', alpha=0.7)
plt.title('Volumen de Datos por Hora (MB)', fontweight='bold')
plt.xlabel('Hora del Día')
plt.ylabel('MB Transferidos')
plt.grid(axis='y', alpha=0.3)
plt.xticks(range(0, 24, 2))

plt.subplot(3, 3, 9)
tcp_vs_udp = df.groupby(['Hora', 'Protocolo']).size().unstack(fill_value=0)
if 'TCP' in tcp_vs_udp.columns:
    plt.plot(tcp_vs_udp.index, tcp_vs_udp['TCP'], 
            marker='o', label='TCP', linewidth=2)
if 'UDP' in tcp_vs_udp.columns:
    plt.plot(tcp_vs_udp.index, tcp_vs_udp['UDP'], 
            marker='s', label='UDP', linewidth=2)
plt.title('TCP vs UDP por Hora', fontweight='bold')
plt.xlabel('Hora del Día')
plt.ylabel('Número de Paquetes')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(range(0, 24, 2))

plt.tight_layout()
ruta_grafico = os.path.join(carpeta_graficos, 'visualizacion_completa.png')
plt.savefig(ruta_grafico, dpi=300, bbox_inches='tight')
print(f"\n[OK] Visualizacion completa guardada: {ruta_grafico}")

heatmap_data = df.groupby(['Hora', 'Minuto']).size().unstack(fill_value=0)
plt.figure(figsize=(20, 8))
sns.heatmap(heatmap_data, cmap='YlOrRd', cbar_kws={'label': 'Número de Paquetes'})
plt.title('Mapa de Calor: Actividad de Red por Hora y Minuto', fontsize=14, fontweight='bold')
plt.xlabel('Minuto', fontsize=12)
plt.ylabel('Hora', fontsize=12)
plt.tight_layout()
ruta_heatmap = os.path.join(carpeta_graficos, 'heatmap_actividad.png')
plt.savefig(ruta_heatmap, dpi=300, bbox_inches='tight')
print(f"[OK] Mapa de calor guardado: {ruta_heatmap}")

print("\n" + "="*70)
print("  REPORTE DE INSIGHTS")
print("="*70)

total_paquetes = len(df)
total_bytes = df['Longitud'].sum()
protocolo_dominante = df['Protocolo'].value_counts().index[0]
hora_pico = df.groupby('Hora').size().idxmax()
puerto_mas_usado = df['Puerto Destino'].value_counts().index[0]
ip_mas_activa = df['IP Origen'].value_counts().index[0]

print(f"\n📊 Total de paquetes capturados: {total_paquetes:,}")
print(f"💾 Volumen total de datos: {total_bytes/1024/1024:.2f} MB")
print(f"🔌 Protocolo dominante: {protocolo_dominante}")
print(f"⏰ Hora pico de tráfico: {hora_pico}:00")
print(f"🚪 Puerto más utilizado: {puerto_mas_usado}")
print(f"🌐 IP más activa: {ip_mas_activa}")

tamano_promedio = df['Longitud'].mean()
paquetes_grandes = len(df[df['Longitud'] > 1000])
print(f"📏 Tamaño promedio de paquete: {tamano_promedio:.2f} bytes")
print(f"📦 Paquetes grandes (>1000 bytes): {paquetes_grandes:,} ({paquetes_grandes/total_paquetes*100:.2f}%)")

print("\n" + "="*70)
print("  ANÁLISIS COMPLETADO")
print("="*70)

if len(df) < 10000:
    print("\n💡 RECOMENDACIÓN:")
    print(f"   Dataset actual: {len(df):,} registros")
    print("   Para visualizaciones más completas y patrones más claros:")
    print("   - Captura al menos 10,000 registros (idealmente 100,000+)")
    print("   - Esto permitirá identificar mejor los patrones de uso")
    print("\n   Comando: python escucha.py")
print("\n" + "="*70)
