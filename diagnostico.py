import pandas as pd
import os
from datetime import datetime

print("="*80)
print(" "*25 + "DIAGNÓSTICO DEL PROYECTO")
print(" "*20 + "Análisis de Tráfico de Red Wi-Fi")
print("="*80)

archivos_csv = [
    "captura_red_dia1.csv",
    "captura_red_dia2.csv",
    "captura_red_dia3.csv"
]

print("\n📁 ESTADO DE LOS DATASETS")
print("-" * 80)

total_registros = 0
datasets_info = []

for archivo in archivos_csv:
    if os.path.exists(archivo):
        df = pd.read_csv(archivo)
        registros = len(df)
        total_registros += registros
        
        tamano_mb = os.path.getsize(archivo) / 1024 / 1024
        
        ips_unicas = df['IP Origen'].nunique() if 'IP Origen' in df.columns else 0
        
        if 'Timestamp' in df.columns:
            df['Timestamp'] = pd.to_datetime(df['Timestamp'])
            duracion = df['Timestamp'].max() - df['Timestamp'].min()
            duracion_str = str(duracion).split('.')[0]
        else:
            duracion_str = "Desconocido"
        
        datasets_info.append({
            'archivo': archivo,
            'registros': registros,
            'tamano': tamano_mb,
            'ips': ips_unicas,
            'duracion': duracion_str
        })
        
        print(f"\n  ✓ {archivo}")
        print(f"    Registros: {registros:,}")
        print(f"    Tamaño: {tamano_mb:.2f} MB")
        print(f"    IPs únicas: {ips_unicas}")
        print(f"    Duración: {duracion_str}")
    else:
        print(f"\n  ✗ {archivo} - NO ENCONTRADO")

print("\n" + "-" * 80)
print(f"TOTAL ACUMULADO: {total_registros:,} registros")
print(f"META DEL PROYECTO: 300,000 registros (100,000 por día)")
print(f"PROGRESO: {(total_registros/300000)*100:.2f}%")

progreso_barra = int((total_registros/300000)*50)
barra = "█" * progreso_barra + "░" * (50 - progreso_barra)
print(f"[{barra}]")

print("\n" + "="*80)
print("🎯 REQUISITOS POR TIPO DE ANÁLISIS")
print("="*80)

analisis_requisitos = [
    {
        'nombre': 'Visualización Básica',
        'minimo': 100,
        'recomendado': 1000,
        'optimo': 10000,
        'script': 'analisis_visualizacion.py',
        'viable': total_registros >= 100
    },
    {
        'nombre': 'Clasificación KNN',
        'minimo': 500,
        'recomendado': 5000,
        'optimo': 50000,
        'script': 'analisis_knn.py',
        'viable': total_registros >= 500
    },
    {
        'nombre': 'Clustering K-Means',
        'minimo': 1000,
        'recomendado': 10000,
        'optimo': 50000,
        'script': 'analisis_kmeans.py',
        'viable': total_registros >= 1000 and len(datasets_info) > 0 and datasets_info[0].get('ips', 0) >= 5
    },
    {
        'nombre': 'Análisis Predictivo',
        'minimo': 1000,
        'recomendado': 10000,
        'optimo': 100000,
        'script': 'analisis_predictivo.py',
        'viable': total_registros >= 1000
    }
]

for analisis in analisis_requisitos:
    print(f"\n{'─' * 80}")
    print(f"📊 {analisis['nombre']}")
    print(f"{'─' * 80}")
    
    estado = "✅ VIABLE" if analisis['viable'] else "❌ NO VIABLE"
    print(f"   Estado: {estado}")
    print(f"   Script: {analisis['script']}")
    print(f"\n   Requisitos:")
    print(f"     • Mínimo funcional: {analisis['minimo']:,} registros")
    print(f"     • Recomendado: {analisis['recomendado']:,} registros")
    print(f"     • Óptimo: {analisis['optimo']:,} registros")
    print(f"\n   Tu dataset: {total_registros:,} registros")
    
    if total_registros < analisis['minimo']:
        faltante = analisis['minimo'] - total_registros
        print(f"   ⚠️  Faltan {faltante:,} registros para el mínimo")
    elif total_registros < analisis['recomendado']:
        faltante = analisis['recomendado'] - total_registros
        print(f"   ⚠️  Faltan {faltante:,} registros para resultados robustos")
    elif total_registros < analisis['optimo']:
        faltante = analisis['optimo'] - total_registros
        print(f"   ✓  Funcional, pero {faltante:,} registros para óptimo")
    else:
        print(f"   ✓  Dataset óptimo para este análisis")

print("\n" + "="*80)
print("💡 RECOMENDACIONES")
print("="*80)

if total_registros < 1000:
    print("\n⚠️  PRIORIDAD ALTA: Aumentar el dataset")
    print("\n   Tu dataset actual es muy pequeño para análisis significativos.")
    print("   Necesitas capturar más datos urgentemente.")
    print("\n   Estrategia recomendada:")
    print("   1. Ejecutar: python escucha.py (como administrador)")
    print("   2. Dejar capturando al menos 2-3 horas continuas")
    print("   3. Generar tráfico:")
    print("      • Streaming de video (YouTube, Netflix)")
    print("      • Descargas grandes")
    print("      • Navegación web activa")
    print("      • Conectar múltiples dispositivos")
    print("\n   Con actividad moderada:")
    print("   • 1 hora = ~10,000-20,000 paquetes")
    print("   • 3 horas = ~30,000-60,000 paquetes")
    print("   • 6 horas = ~60,000-120,000 paquetes")

elif total_registros < 10000:
    print("\n📈 Dataset funcional, pero mejorable")
    print("\n   Puedes ejecutar análisis básicos, pero los resultados")
    print("   serán más robustos con más datos.")
    print("\n   Recomendación:")
    print(f"   • Actual: {total_registros:,} registros")
    print(f"   • Meta próxima: 10,000 registros")
    print(f"   • Faltan: {10000 - total_registros:,} registros")
    print("\n   Tiempo estimado: 1-2 horas de captura adicional")

elif total_registros < 100000:
    print("\n✓ Dataset bueno para análisis académico")
    print("\n   Tienes suficientes datos para realizar análisis robustos.")
    print(f"   Actual: {total_registros:,} registros")
    print(f"   Meta del proyecto: 100,000 por día")
    print(f"   Progreso: {(total_registros/100000)*100:.1f}% del objetivo de un día")

else:
    print("\n🎉 ¡Excelente! Dataset óptimo")
    print("\n   Tienes suficientes datos para análisis profesionales.")
    print(f"   Total: {total_registros:,} registros")
    print("\n   Puedes proceder con todos los análisis:")
    print("   • python ejecutar_analisis_completo.py")
    print("   • python generar_reporte.py")

print("\n" + "="*80)
print("🔍 ANÁLISIS DE CALIDAD DE DATOS")
print("="*80)

if datasets_info:
    primer_dataset = datasets_info[0]['archivo']
    if os.path.exists(primer_dataset):
        df = pd.read_csv(primer_dataset)
        
        print(f"\nAnalizando: {primer_dataset}")
        print(f"\nColumnas detectadas ({len(df.columns)}):")
        for col in df.columns:
            print(f"  • {col}")
        
        if 'Protocolo' in df.columns:
            print(f"\nDistribución de protocolos:")
            for proto, count in df['Protocolo'].value_counts().head(5).items():
                porcentaje = (count / len(df)) * 100
                print(f"  • {proto}: {count} ({porcentaje:.1f}%)")
        
        if 'Tipo Servicio' in df.columns:
            print(f"\nServicios más comunes:")
            for servicio, count in df['Tipo Servicio'].value_counts().head(5).items():
                porcentaje = (count / len(df)) * 100
                print(f"  • {servicio}: {count} ({porcentaje:.1f}%)")
        
        if 'IP Origen' in df.columns:
            ips_unicas = df['IP Origen'].nunique()
            print(f"\nDispositivos únicos detectados: {ips_unicas}")
            if ips_unicas < 3:
                print("  ⚠️  Muy pocos dispositivos para clustering")
                print("      Conecta más dispositivos a la red")
            elif ips_unicas < 10:
                print("  ⚠️  Clustering funcionará pero con pocos grupos")
            else:
                print("  ✓  Suficientes dispositivos para clustering")

print("\n" + "="*80)
print("📋 PRÓXIMOS PASOS SUGERIDOS")
print("="*80)

if total_registros < 1000:
    print("\n1. ⚠️  URGENTE: Capturar más datos")
    print("   Comando: python escucha.py")
    print("   Objetivo: Al menos 10,000 registros")
    print("\n2. Verificar que Npcap esté instalado correctamente")
    print("   Comando: python verificar_instalacion.py")
    print("\n3. Ejecutar como administrador")

elif total_registros < 10000:
    print("\n1. Capturar más datos para análisis robustos")
    print("   Comando: python escucha.py")
    print(f"   Faltan: {10000 - total_registros:,} registros para meta básica")
    print("\n2. Puedes ejecutar análisis preliminares:")
    print("   Comando: python analisis_visualizacion.py")
    print("   Comando: python analisis_knn.py")

else:
    print("\n1. ✓ Ejecutar análisis completo:")
    print("   Comando: python ejecutar_analisis_completo.py")
    print("\n2. ✓ Generar reporte ejecutivo:")
    print("   Comando: python generar_reporte.py")
    print("\n3. Si quieres más datos, continúa capturando:")
    print("   Comando: python escucha.py")

print("\n" + "="*80)
print(" "*25 + "FIN DEL DIAGNÓSTICO")
print("="*80 + "\n")
