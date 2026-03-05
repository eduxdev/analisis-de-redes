# Sistema de Análisis de Tráfico de Red Wi-Fi

Proyecto académico de Ingeniería en Sistemas para captura y análisis de tráfico de red utilizando técnicas de Machine Learning.

## 📋 Descripción

Sistema completo de monitoreo y análisis de tráfico de red que captura paquetes durante 3 días y aplica:
- Clasificación con KNN
- Clustering con K-Means
- Análisis Predictivo con Random Forest
- Visualizaciones avanzadas

## 🚀 Instalación

### Requisitos Previos

- Python 3.8 o superior
- Npcap (instalado en modo compatibilidad WinPcap)
- Permisos de administrador para captura de paquetes

### Instalación de Dependencias

```bash
pip install -r requirements.txt
```

## 📊 Uso

### 1. Captura de Datos (3 días)

```bash
# Día 1
python escucha.py  # DIA = 1 en el script

# Día 2
python escucha.py  # DIA = 2 en el script

# Día 3
python escucha.py  # DIA = 3 en el script
```

### 2. Combinar Datasets

```bash
python combinar_dias.py
```

Genera: `captura_red_completa.csv`

### 3. Ejecutar Análisis

```bash
python analisis_visualizacion.py
python analisis_knn.py
python analisis_kmeans.py
python analisis_predictivo.py
```

Los gráficos se guardan automáticamente en la carpeta `graficos/`

### 4. Generar Reporte

```bash
python generar_reporte.py
```

## 📁 Estructura del Proyecto

```
Analisis/
├── escucha.py                  # Script de captura de tráfico
├── combinar_dias.py            # Combina los 3 días de captura
├── analisis_visualizacion.py  # Análisis exploratorio
├── analisis_knn.py             # Clasificación KNN
├── analisis_kmeans.py          # Clustering K-Means
├── analisis_predictivo.py     # Predicción con Random Forest
├── generar_reporte.py          # Generador de reportes
├── diagnostico.py              # Diagnóstico del proyecto
├── verificar_instalacion.py   # Verificar dependencias
├── requirements.txt            # Dependencias Python
├── graficos/                   # Gráficos generados
└── docs/                       # Documentación adicional
```

## 📊 Campos Capturados

- Fecha y Hora (timestamp con milisegundos)
- IP Origen / IP Destino
- Puerto Origen / Puerto Destino
- Protocolo (TCP/UDP/Otro)
- Longitud del paquete
- Tipo de Servicio (HTTP, HTTPS, DNS, etc.)
- Nombre del Equipo
- Clasificación (Local/Remoto)

## 🧪 Análisis Implementados

### 1. Clasificación KNN
Identifica automáticamente el tipo de tráfico:
- Web (HTTP/HTTPS)
- DNS
- Streaming
- Email
- Acceso Remoto

### 2. Clustering K-Means
Agrupa dispositivos por comportamiento:
- Navegación ligera
- Streaming intensivo
- Dispositivos IoT
- Servicios en background

### 3. Análisis Predictivo
Predice patrones de tráfico futuro usando características temporales.

## 📈 Visualizaciones Generadas

- Panel completo de métricas de red
- Mapa de calor de actividad por hora
- Matriz de confusión KNN
- Optimización de parámetros
- Gráficos de clusters
- Predicciones temporales

## 🛠️ Solución de Problemas

Ver documentación en:
- `INSTRUCCIONES_SIMPLES.md`
- `SOLUCION_ENCODING.md`

## 📚 Documentación

- `README.md` - Este archivo
- `GUIA_RAPIDA.md` - Guía de inicio rápido
- `CAMBIOS.md` - Historial de cambios
- `INSTRUCCIONES_SIMPLES.md` - Pasos básicos

## 👨‍💻 Autor

Proyecto académico - Ingeniería en Sistemas

## 📄 Licencia

Proyecto de uso académico exclusivamente.
