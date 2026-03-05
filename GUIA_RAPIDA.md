# ⚡ Guía Rápida de Uso

## 🚀 Inicio Rápido (3 Pasos)

### ✅ Paso 1: Verificar Instalación

```bash
python verificar_instalacion.py
```

**Si hay módulos faltantes:**
```bash
pip install -r requirements.txt
```

### ✅ Paso 2: Capturar Datos (Ejecutar como Administrador)

```bash
python escucha.py
```

- ⏱️ **Tiempo estimado:** 4-8 horas para 100,000 paquetes
- 💾 **Guardado automático** cada 5,000 paquetes
- ⚠️ **Importante:** No cerrar la ventana durante la captura
- 🛑 **Detener:** Ctrl+C (guarda automáticamente)

**Para capturar 3 días:**
1. Editar línea 7 de `escucha.py`: `DIA = 1`
2. Ejecutar captura completa
3. Cambiar a `DIA = 2`, ejecutar de nuevo
4. Cambiar a `DIA = 3`, ejecutar de nuevo

### ✅ Paso 3: Ejecutar Análisis

**Opción A - Automático (Recomendado):**
```bash
python ejecutar_analisis_completo.py
```

**Opción B - Manual (uno por uno):**
```bash
python analisis_visualizacion.py
python analisis_knn.py
python analisis_kmeans.py
python analisis_predictivo.py
```

---

## 📋 Checklist del Proyecto

### Antes de Comenzar
- [ ] Python 3.8+ instalado
- [ ] Npcap instalado (modo WinPcap compatible)
- [ ] Ejecutar `python verificar_instalacion.py`
- [ ] Todas las librerías instaladas (requirements.txt)
- [ ] Permisos de administrador disponibles

### Durante la Captura (Día 1)
- [ ] Variable `DIA = 1` configurada
- [ ] Script ejecutado como administrador
- [ ] Captura iniciada correctamente
- [ ] IP local detectada
- [ ] Al menos 100,000 paquetes capturados
- [ ] Archivo `captura_red_dia1.csv` generado

### Durante la Captura (Día 2)
- [ ] Variable `DIA = 2` configurada
- [ ] Captura completada
- [ ] Archivo `captura_red_dia2.csv` generado

### Durante la Captura (Día 3)
- [ ] Variable `DIA = 3` configurada
- [ ] Captura completada
- [ ] Archivo `captura_red_dia3.csv` generado

### Análisis de Datos Combinados (NUEVO ⭐)
- [ ] Ejecutar análisis combinado: `python analisis_3dias_combinado.py`
- [ ] Verificar archivo `captura_red_completa.csv` generado
- [ ] Todos los análisis ejecutados sobre dataset combinado
- [ ] Generar reporte combinado: `python generar_reporte_combinado.py`

### Análisis de Datos Individuales (Opcional)
- [ ] Ejecutar análisis exploratorio
- [ ] Ejecutar clasificación KNN
- [ ] Ejecutar clustering K-Means
- [ ] Ejecutar análisis predictivo
- [ ] Generar reporte por día: `python generar_reporte.py`

### Archivos Generados (Verificar)
- [ ] `knn_matriz_confusion.png`
- [ ] `knn_optimizacion_k.png`
- [ ] `kmeans_optimizacion.png`
- [ ] `kmeans_clusters.png`
- [ ] `dispositivos_clustering.csv`
- [ ] `visualizacion_completa.png`
- [ ] `heatmap_actividad.png`
- [ ] `analisis_predictivo.png`
- [ ] `prediccion_24h.png`
- [ ] `REPORTE_ANALISIS_[fecha].txt`

### Documentación Final
- [ ] Revisar README.md
- [ ] Leer reporte ejecutivo generado
- [ ] Preparar presentación con gráficos
- [ ] Documentar hallazgos principales

---

## 🔧 Comandos Útiles

### Verificar cantidad de registros en CSV:
```bash
# Windows PowerShell
(Get-Content captura_red_dia1.csv | Measure-Object -Line).Lines - 1
```

### Ver primeras líneas del CSV:
```bash
# Windows PowerShell
Get-Content captura_red_dia1.csv -First 20
```

### Combinar CSVs de múltiples días:
```bash
python combinar_dias.py
```

### **NUEVO ⭐ Análisis completo de 3 días combinados:**
```bash
# Combina los 3 días y ejecuta todos los análisis
python analisis_3dias_combinado.py
```

### Generar reporte ejecutivo (un día):
```bash
python generar_reporte.py
```

### **NUEVO ⭐ Generar reporte de 3 días combinados:**
```bash
python generar_reporte_combinado.py
```

### Ver diagnóstico completo del proyecto:
```bash
python diagnostico.py
```

---

## ⚠️ Solución Rápida de Problemas

| Problema | Solución |
|----------|----------|
| **"No se capturaron paquetes"** | 1. Reinstalar Npcap con modo WinPcap<br>2. Ejecutar como administrador<br>3. Desactivar VPN temporalmente |
| **"ModuleNotFoundError"** | `pip install -r requirements.txt` |
| **Captura muy lenta** | 1. Aumentar actividad de red (streaming, descargas)<br>2. Conectar más dispositivos al Wi-Fi<br>3. Navegar activamente |
| **Error en análisis KNN** | Verificar que haya >1000 registros en CSV |
| **Gráficos no se generan** | 1. Verificar matplotlib instalado<br>2. Cerrar ventanas de gráficos previas |
| **CSV corrupto** | Verificar encoding UTF-8, eliminar y recapturar |

---

## 📊 ¿Cuántos registros necesito?

| Tipo de Análisis | Mínimo Recomendado | Óptimo |
|------------------|-------------------|--------|
| **Visualización** | 1,000 | 10,000+ |
| **KNN** | 5,000 | 50,000+ |
| **K-Means** | 1,000 (con suficientes IPs únicas) | 20,000+ |
| **Predictivo** | 10,000 | 100,000+ |

**Meta del proyecto:** 100,000 registros por día = **300,000 total**

---

## 💡 Consejos para Mejorar la Captura

1. **Hora del día:** Capturar durante horas de alta actividad (18:00-23:00)
2. **Actividades sugeridas durante captura:**
   - Ver streaming de video (Netflix, YouTube)
   - Descargar archivos grandes
   - Videollamadas (Zoom, Teams)
   - Juegos online
   - Navegación web activa
3. **Dispositivos:** Conectar múltiples dispositivos al Wi-Fi
4. **Duración:** Dejar capturando toda la noche si es necesario

---

## 📈 Interpretación de Resultados

### KNN - Clasificación
- **Precisión >0.80:** Excelente
- **Precisión 0.60-0.80:** Bueno
- **Precisión <0.60:** Regular (aumentar datos o ajustar features)

### K-Means - Clustering
- **Silhouette >0.5:** Clusters bien definidos
- **Silhouette 0.3-0.5:** Clusters aceptables
- **Silhouette <0.3:** Clusters poco definidos

### Análisis Predictivo
- **R² >0.7:** Modelo muy bueno
- **R² 0.5-0.7:** Modelo aceptable
- **R² <0.5:** Modelo débil (necesita más features o datos)

---

## 🎓 Estructura de Entrega Sugerida

```
Proyecto_Analisis_Red/
│
├── 📄 Documentación/
│   ├── README.md
│   ├── GUIA_RAPIDA.md
│   └── REPORTE_ANALISIS_[fecha].txt
│
├── 💾 Datos/
│   ├── captura_red_dia1.csv
│   ├── captura_red_dia2.csv
│   ├── captura_red_dia3.csv
│   └── dispositivos_clustering.csv
│
├── 🐍 Scripts/
│   ├── escucha.py
│   ├── analisis_knn.py
│   ├── analisis_kmeans.py
│   ├── analisis_visualizacion.py
│   ├── analisis_predictivo.py
│   └── ejecutar_analisis_completo.py
│
├── 📊 Gráficos/
│   ├── visualizacion_completa.png
│   ├── heatmap_actividad.png
│   ├── knn_matriz_confusion.png
│   ├── knn_optimizacion_k.png
│   ├── kmeans_optimizacion.png
│   ├── kmeans_clusters.png
│   ├── analisis_predictivo.png
│   └── prediccion_24h.png
│
└── 📋 Presentación/
    ├── Diapositivas.pptx
    └── Conclusiones.docx
```

---

## ⏱️ Cronograma Sugerido

| Día | Actividad | Duración |
|-----|-----------|----------|
| **1** | Instalación y configuración | 1 hora |
| **1** | Primera captura (Día 1) | 6-8 horas |
| **2** | Segunda captura (Día 2) | 6-8 horas |
| **3** | Tercera captura (Día 3) | 6-8 horas |
| **4** | Ejecutar todos los análisis | 1 hora |
| **4** | Generar reportes | 30 min |
| **5** | Interpretar resultados | 2 horas |
| **5** | Preparar presentación | 2 horas |

**Total:** ~5 días de trabajo

---

## 📞 Recursos Adicionales

- **Documentación Scapy:** https://scapy.readthedocs.io/
- **Scikit-learn:** https://scikit-learn.org/
- **Pandas:** https://pandas.pydata.org/
- **Npcap:** https://npcap.com/

---

**¡Éxito en tu proyecto!** 🎓✨
dir