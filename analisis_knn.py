import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Crear carpeta para graficos
carpeta_graficos = "graficos"
if not os.path.exists(carpeta_graficos):
    os.makedirs(carpeta_graficos)
    print(f"[+] Carpeta '{carpeta_graficos}' creada")

print("="*70)
print("  ANÁLISIS KNN - CLASIFICACIÓN DE TIPOS DE TRÁFICO")
print("="*70)

archivo_csv = "captura_red_dia1.csv"
df = pd.read_csv(archivo_csv)

print(f"\n[+] Dataset cargado: {len(df):,} registros")
print(f"[+] Columnas: {list(df.columns)}")

df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df['Hora'] = df['Timestamp'].dt.hour
df['Minuto'] = df['Timestamp'].dt.minute

def clasificar_trafico(row):
    puerto_dst = row['Puerto Destino']
    longitud = row['Longitud']
    
    if puerto_dst == 80 or puerto_dst == 443:
        return 'Web'
    elif puerto_dst == 53:
        return 'DNS'
    elif puerto_dst in [20, 21]:
        return 'FTP'
    elif puerto_dst in [25, 587, 465]:
        return 'Email'
    elif puerto_dst in [3389, 22]:
        return 'RemoteAccess'
    elif longitud > 1000:
        return 'Streaming'
    else:
        return 'Otro'

df['Tipo_Trafico'] = df.apply(clasificar_trafico, axis=1)

print("\n[+] Distribución de tipos de tráfico:")
distribucion = df['Tipo_Trafico'].value_counts()
print(distribucion)

if len(df) < 1000:
    print("\n[⚠] ADVERTENCIA: Dataset pequeño detectado")
    print(f"    Tienes {len(df)} registros, se recomienda tener al menos 10,000")
    print("    Los resultados pueden no ser representativos.")
    print("    Continúa capturando más datos para mejores análisis.\n")

clases_pequenas = distribucion[distribucion < 5]
if len(clases_pequenas) > 0:
    print("\n[⚠] Clases con pocas muestras (<5):")
    for clase, cantidad in clases_pequenas.items():
        print(f"    - {clase}: {cantidad} muestras")
    print("    Estas clases pueden causar problemas en el modelo.\n")

features = ['Puerto Origen', 'Puerto Destino', 'Longitud', 'Hora', 'Minuto']

le_protocolo = LabelEncoder()
df['Protocolo_Encoded'] = le_protocolo.fit_transform(df['Protocolo'])
features.append('Protocolo_Encoded')

le_equipo = LabelEncoder()
df['Equipo_Encoded'] = le_equipo.fit_transform(df['Equipo Local'])
features.append('Equipo_Encoded')

X = df[features]
y = df['Tipo_Trafico']

try:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
except ValueError as e:
    print(f"\n[!] Error al dividir datos con stratify: {e}")
    print("    Algunas clases tienen muy pocas muestras.")
    print("    Dividiendo datos sin estratificación...\n")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=None
    )

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("\n" + "="*70)
print("  ENTRENAMIENTO DEL MODELO KNN")
print("="*70)

mejores_k = []
for k in range(3, 21, 2):
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train_scaled, y_train)
    score = knn.score(X_test_scaled, y_test)
    mejores_k.append((k, score))
    print(f"k={k:2d} -> Precisión: {score:.4f}")

mejor_k = max(mejores_k, key=lambda x: x[1])[0]
print(f"\n[✓] Mejor valor de k: {mejor_k}")

knn_final = KNeighborsClassifier(n_neighbors=mejor_k)
knn_final.fit(X_train_scaled, y_train)
y_pred = knn_final.predict(X_test_scaled)

print("\n" + "="*70)
print("  RESULTADOS DEL MODELO")
print("="*70)
print(f"\nPrecisión del modelo: {accuracy_score(y_test, y_pred):.4f}")
print("\nReporte de clasificación:")
print(classification_report(y_test, y_pred, zero_division=0))

cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=sorted(y.unique()), 
            yticklabels=sorted(y.unique()))
plt.title(f'Matriz de Confusión - KNN (k={mejor_k})', fontsize=14, fontweight='bold')
plt.xlabel('Predicción', fontsize=12)
plt.ylabel('Real', fontsize=12)
plt.tight_layout()
ruta_matriz = os.path.join(carpeta_graficos, 'knn_matriz_confusion.png')
plt.savefig(ruta_matriz, dpi=300, bbox_inches='tight')
print(f"\n[OK] Grafico guardado: {ruta_matriz}")

plt.figure(figsize=(10, 6))
ks = [x[0] for x in mejores_k]
scores = [x[1] for x in mejores_k]
plt.plot(ks, scores, marker='o', linewidth=2, markersize=8)
plt.axvline(x=mejor_k, color='r', linestyle='--', label=f'Mejor k={mejor_k}')
plt.title('Precisión del modelo KNN según valor de k', fontsize=14, fontweight='bold')
plt.xlabel('Valor de k', fontsize=12)
plt.ylabel('Precisión', fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
ruta_optimizacion = os.path.join(carpeta_graficos, 'knn_optimizacion_k.png')
plt.savefig(ruta_optimizacion, dpi=300, bbox_inches='tight')
print(f"[OK] Grafico guardado: {ruta_optimizacion}")

print("\n" + "="*70)
print("  ANÁLISIS COMPLETADO")
print("="*70)

if len(df) < 10000:
    print("\n💡 RECOMENDACIÓN:")
    print(f"   Actualmente tienes {len(df):,} registros.")
    print("   Para un análisis más robusto y preciso:")
    print("   - Captura al menos 10,000 registros (idealmente 100,000+)")
    print("   - Ejecuta la captura durante varias horas")
    print("   - Aumenta la actividad de red (streaming, descargas, navegación)")
    print("\n   Comando: python escucha.py")
print("\n" + "="*70)
