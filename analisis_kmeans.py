import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Crear carpeta para graficos
carpeta_graficos = "graficos"
if not os.path.exists(carpeta_graficos):
    os.makedirs(carpeta_graficos)
    print(f"[+] Carpeta '{carpeta_graficos}' creada")

print("="*70)
print("  ANÁLISIS K-MEANS - CLUSTERING DE DISPOSITIVOS")
print("="*70)

archivo_csv = "captura_red_dia1.csv"
df = pd.read_csv(archivo_csv)

print(f"\n[+] Dataset cargado: {len(df):,} registros")

dispositivos = df.groupby('IP Origen').agg({
    'Longitud': ['sum', 'mean', 'count'],
    'Puerto Destino': lambda x: x.nunique(),
    'Protocolo': lambda x: (x == 'TCP').sum()
}).reset_index()

dispositivos.columns = ['IP', 'Total_Bytes', 'Promedio_Bytes', 'Total_Paquetes', 
                        'Puertos_Unicos', 'Paquetes_TCP']

dispositivos['Ratio_TCP'] = dispositivos['Paquetes_TCP'] / dispositivos['Total_Paquetes']

print(f"\n[+] Dispositivos identificados: {len(dispositivos)}")

if len(dispositivos) < 5:
    print("\n[⚠] ADVERTENCIA: Muy pocos dispositivos detectados")
    print(f"    Solo se identificaron {len(dispositivos)} dispositivos.")
    print("    Se recomienda tener al menos 10 dispositivos para clustering.")
    print("    Captura más datos con diferentes IPs de origen.\n")

if len(dispositivos) < 3:
    print("[ERROR] No hay suficientes dispositivos para clustering.")
    print("        Se necesitan al menos 3 dispositivos diferentes.")
    print("        Captura más tráfico de red y vuelve a ejecutar el análisis.")
    exit(1)

print("\nPrimeros 5 dispositivos:")
print(dispositivos.head())

features = ['Total_Bytes', 'Promedio_Bytes', 'Total_Paquetes', 
            'Puertos_Unicos', 'Ratio_TCP']

X = dispositivos[features]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("\n" + "="*70)
print("  DETERMINACIÓN DEL NÚMERO ÓPTIMO DE CLUSTERS")
print("="*70)

inercias = []
silhouette_scores = []
K_range = range(2, min(11, len(dispositivos)))

if len(dispositivos) < 4:
    K_range = range(2, len(dispositivos) + 1)
    print(f"[!] Ajustando rango de k a {list(K_range)} debido a pocos dispositivos\n")

for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    inercias.append(kmeans.inertia_)
    score = silhouette_score(X_scaled, kmeans.labels_)
    silhouette_scores.append(score)
    print(f"k={k} -> Inercia: {kmeans.inertia_:.2f}, Silhouette: {score:.4f}")

mejor_k = K_range[silhouette_scores.index(max(silhouette_scores))]
print(f"\n[✓] Número óptimo de clusters (Silhouette): {mejor_k}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(K_range, inercias, marker='o', linewidth=2, markersize=8)
axes[0].set_title('Método del Codo', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Número de Clusters (k)', fontsize=12)
axes[0].set_ylabel('Inercia', fontsize=12)
axes[0].grid(True, alpha=0.3)

axes[1].plot(K_range, silhouette_scores, marker='s', color='green', linewidth=2, markersize=8)
axes[1].axvline(x=mejor_k, color='r', linestyle='--', label=f'Mejor k={mejor_k}')
axes[1].set_title('Coeficiente de Silhouette', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Número de Clusters (k)', fontsize=12)
axes[1].set_ylabel('Silhouette Score', fontsize=12)
axes[1].grid(True, alpha=0.3)
axes[1].legend()

plt.tight_layout()
ruta_optimizacion = os.path.join(carpeta_graficos, 'kmeans_optimizacion.png')
plt.savefig(ruta_optimizacion, dpi=300, bbox_inches='tight')
print(f"\n[OK] Grafico guardado: {ruta_optimizacion}")

print("\n" + "="*70)
print(f"  CLUSTERING CON K={mejor_k}")
print("="*70)

kmeans_final = KMeans(n_clusters=mejor_k, random_state=42, n_init=10)
dispositivos['Cluster'] = kmeans_final.fit_predict(X_scaled)

print("\nDistribución de dispositivos por cluster:")
print(dispositivos['Cluster'].value_counts().sort_index())

print("\nCaracterísticas promedio por cluster:")
caracteristicas_clusters = dispositivos.groupby('Cluster')[features].mean()
print(caracteristicas_clusters)

dispositivos['Tipo_Dispositivo'] = dispositivos['Cluster'].map({
    i: f'Grupo_{i+1}' for i in range(mejor_k)
})

if 'Total_Bytes' in features and 'Total_Paquetes' in features:
    plt.figure(figsize=(12, 8))
    scatter = plt.scatter(dispositivos['Total_Paquetes'], 
                         dispositivos['Total_Bytes'],
                         c=dispositivos['Cluster'], 
                         cmap='viridis', 
                         s=100, 
                         alpha=0.6,
                         edgecolors='black')
    
    plt.colorbar(scatter, label='Cluster')
    plt.title(f'Clustering de Dispositivos (K={mejor_k})', fontsize=14, fontweight='bold')
    plt.xlabel('Total de Paquetes', fontsize=12)
    plt.ylabel('Total de Bytes', fontsize=12)
    plt.grid(True, alpha=0.3)
    
    centroids = scaler.inverse_transform(kmeans_final.cluster_centers_)
    centroid_paquetes = centroids[:, features.index('Total_Paquetes')]
    centroid_bytes = centroids[:, features.index('Total_Bytes')]
    plt.scatter(centroid_paquetes, centroid_bytes, 
               marker='X', s=500, c='red', 
               edgecolors='black', linewidths=2,
               label='Centroides')
    plt.legend()
    
    plt.tight_layout()
    ruta_clusters = os.path.join(carpeta_graficos, 'kmeans_clusters.png')
    plt.savefig(ruta_clusters, dpi=300, bbox_inches='tight')
    print(f"\n[OK] Grafico guardado: {ruta_clusters}")

dispositivos_resultado = dispositivos[['IP', 'Total_Paquetes', 'Total_Bytes', 
                                       'Puertos_Unicos', 'Cluster', 'Tipo_Dispositivo']]
ruta_csv = os.path.join(carpeta_graficos, 'dispositivos_clustering.csv')
dispositivos_resultado.to_csv(ruta_csv, index=False)
print(f"[OK] Resultados guardados: {ruta_csv}")

print("\n" + "="*70)
print("  ANÁLISIS COMPLETADO")
print("="*70)

if len(dispositivos) < 10:
    print("\n💡 RECOMENDACIÓN:")
    print(f"   Actualmente tienes {len(dispositivos)} dispositivos únicos.")
    print("   Para un análisis de clustering más significativo:")
    print("   - Conecta más dispositivos a la red (móviles, tablets, IoT)")
    print("   - Captura tráfico durante más tiempo")
    print("   - Ideal: 10+ dispositivos con comportamientos diferentes")
    print("\n   Comando: python escucha.py")
print("\n" + "="*70)
