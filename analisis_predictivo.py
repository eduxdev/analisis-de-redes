import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Crear carpeta para graficos
carpeta_graficos = "graficos"
if not os.path.exists(carpeta_graficos):
    os.makedirs(carpeta_graficos)
    print(f"[+] Carpeta '{carpeta_graficos}' creada")

print("="*70)
print("  ANÁLISIS PREDICTIVO - PREDICCIÓN DE TRÁFICO")
print("="*70)

archivo_csv = "captura_red_dia1.csv"
df = pd.read_csv(archivo_csv)

print(f"\n[+] Dataset cargado: {len(df):,} registros")

if len(df) < 1000:
    print("\n[⚠] ADVERTENCIA: Dataset pequeño detectado")
    print(f"    Tienes {len(df)} registros, se recomienda tener al menos 10,000")
    print("    El modelo predictivo puede no ser preciso.\n")

df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df['Hora'] = df['Timestamp'].dt.hour
df['Minuto'] = df['Timestamp'].dt.minute
df['Dia_Semana'] = df['Timestamp'].dt.dayofweek

if len(df) < 100:
    print("\n[ERROR] Dataset demasiado pequeño para análisis predictivo")
    print(f"        Tienes {len(df)} registros.")
    print("        Se necesitan al menos 100 registros (idealmente 10,000+).")
    print("\n💡 SOLUCIÓN:")
    print("   1. Captura más datos: python escucha.py")
    print("   2. Deja la captura corriendo al menos 30-60 minutos")
    print("   3. Genera actividad de red (streaming, descargas, navegación)")
    print("\n   El análisis predictivo requiere suficientes datos temporales.\n")
    exit(1)

trafico_agregado = df.groupby(['Hora', 'Minuto']).agg({
    'Longitud': 'sum',
    'IP Origen': 'count'
}).reset_index()

trafico_agregado.columns = ['Hora', 'Minuto', 'Bytes_Total', 'Num_Paquetes']

trafico_agregado['Periodo_5min'] = trafico_agregado['Minuto'] // 5
trafico_agregado = trafico_agregado.groupby(['Hora', 'Periodo_5min']).agg({
    'Bytes_Total': 'sum',
    'Num_Paquetes': 'sum'
}).reset_index()

trafico_agregado['Minuto_Del_Dia'] = trafico_agregado['Hora'] * 60 + trafico_agregado['Periodo_5min'] * 5

for i in range(1, 4):
    trafico_agregado[f'Paquetes_Lag_{i}'] = trafico_agregado['Num_Paquetes'].shift(i).fillna(0)
    trafico_agregado[f'Bytes_Lag_{i}'] = trafico_agregado['Bytes_Total'].shift(i).fillna(0)

trafico_agregado['Media_Movil_3'] = trafico_agregado['Num_Paquetes'].rolling(window=3, min_periods=1).mean()

trafico_agregado = trafico_agregado.dropna()

print(f"\n[+] Datos agregados: {len(trafico_agregado)} intervalos de 5 minutos")

if len(trafico_agregado) < 10:
    print("\n[ERROR] Dataset insuficiente para análisis predictivo")
    print(f"        Solo hay {len(trafico_agregado)} intervalos de 5 minutos.")
    print("        Se necesitan al menos 10 intervalos (50 minutos de datos).")
    print("\n💡 SOLUCIÓN:")
    print("   1. Captura datos durante al menos 1 hora continua")
    print("   2. Necesitas al menos 1,000 paquetes (idealmente 10,000+)")
    print("   3. Ejecuta: python escucha.py")
    print("\n   El análisis predictivo requiere datos temporales suficientes")
    print("   para identificar patrones y tendencias.\n")
    exit(1)

features = ['Hora', 'Periodo_5min', 'Minuto_Del_Dia', 
            'Paquetes_Lag_1', 'Paquetes_Lag_2', 'Paquetes_Lag_3',
            'Bytes_Lag_1', 'Bytes_Lag_2', 'Bytes_Lag_3',
            'Media_Movil_3']

X = trafico_agregado[features]
y = trafico_agregado['Num_Paquetes']

test_size = 0.2 if len(trafico_agregado) >= 20 else 0.3
if len(trafico_agregado) < 5:
    test_size = 1 / len(trafico_agregado)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=test_size, random_state=42, shuffle=False
)

print("\n" + "="*70)
print("  ENTRENAMIENTO DEL MODELO RANDOM FOREST")
print("="*70)

modelo = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10)
modelo.fit(X_train, y_train)

y_pred = modelo.predict(X_test)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print(f"\n[✓] Modelo entrenado exitosamente")
print(f"RMSE: {rmse:.2f}")
print(f"R² Score: {r2:.4f}")

importancias = pd.DataFrame({
    'Feature': features,
    'Importancia': modelo.feature_importances_
}).sort_values('Importancia', ascending=False)

print("\n[+] Importancia de características:")
print(importancias.to_string(index=False))

fig, axes = plt.subplots(2, 2, figsize=(16, 12))

axes[0, 0].plot(y_test.values, label='Real', linewidth=2)
axes[0, 0].plot(y_pred, label='Predicción', linewidth=2, alpha=0.7)
axes[0, 0].set_title('Predicción vs Real - Número de Paquetes', fontweight='bold', fontsize=12)
axes[0, 0].set_xlabel('Índice de Muestra')
axes[0, 0].set_ylabel('Número de Paquetes')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

axes[0, 1].scatter(y_test, y_pred, alpha=0.5, s=50)
axes[0, 1].plot([y_test.min(), y_test.max()], 
                [y_test.min(), y_test.max()], 
                'r--', linewidth=2, label='Línea Ideal')
axes[0, 1].set_title('Dispersión: Predicción vs Real', fontweight='bold', fontsize=12)
axes[0, 1].set_xlabel('Valores Reales')
axes[0, 1].set_ylabel('Valores Predichos')
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)

residuos = y_test.values - y_pred
axes[1, 0].scatter(y_pred, residuos, alpha=0.5, s=50)
axes[1, 0].axhline(y=0, color='r', linestyle='--', linewidth=2)
axes[1, 0].set_title('Gráfico de Residuos', fontweight='bold', fontsize=12)
axes[1, 0].set_xlabel('Valores Predichos')
axes[1, 0].set_ylabel('Residuos')
axes[1, 0].grid(True, alpha=0.3)

axes[1, 1].barh(importancias['Feature'], importancias['Importancia'], color='#3498db')
axes[1, 1].set_title('Importancia de Características', fontweight='bold', fontsize=12)
axes[1, 1].set_xlabel('Importancia')
axes[1, 1].grid(axis='x', alpha=0.3)

plt.tight_layout()
ruta_predictivo = os.path.join(carpeta_graficos, 'analisis_predictivo.png')
plt.savefig(ruta_predictivo, dpi=300, bbox_inches='tight')
print(f"\n[OK] Graficos guardados: {ruta_predictivo}")

horas_futuras = pd.DataFrame({
    'Hora': np.repeat(range(24), 12),
    'Periodo_5min': np.tile(range(12), 24)
})

horas_futuras['Minuto_Del_Dia'] = horas_futuras['Hora'] * 60 + horas_futuras['Periodo_5min'] * 5

promedio_paquetes = trafico_agregado['Num_Paquetes'].mean()
promedio_bytes = trafico_agregado['Bytes_Total'].mean()

for i in range(1, 4):
    horas_futuras[f'Paquetes_Lag_{i}'] = promedio_paquetes
    horas_futuras[f'Bytes_Lag_{i}'] = promedio_bytes

horas_futuras['Media_Movil_3'] = promedio_paquetes

predicciones_futuras = modelo.predict(horas_futuras[features])
horas_futuras['Prediccion_Paquetes'] = predicciones_futuras

plt.figure(figsize=(14, 6))
plt.plot(horas_futuras['Minuto_Del_Dia'], 
         horas_futuras['Prediccion_Paquetes'], 
         linewidth=2, color='#e74c3c')
plt.title('Predicción de Tráfico para 24 Horas', fontweight='bold', fontsize=14)
plt.xlabel('Minutos del Día', fontsize=12)
plt.ylabel('Paquetes Predichos', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
ruta_prediccion = os.path.join(carpeta_graficos, 'prediccion_24h.png')
plt.savefig(ruta_prediccion, dpi=300, bbox_inches='tight')
print(f"[OK] Prediccion de 24h guardada: {ruta_prediccion}")

print("\n" + "="*70)
print("  ANÁLISIS PREDICTIVO COMPLETADO")
print("="*70)

if len(df) < 10000:
    print("\n💡 RECOMENDACIÓN:")
    print(f"   Dataset actual: {len(df):,} registros")
    print("   Para predicciones más precisas:")
    print("   - Captura al menos 10,000 registros (idealmente 100,000+)")
    print("   - Más datos = patrones temporales más confiables")
    print("\n   Comando: python escucha.py")
print("\n" + "="*70)
