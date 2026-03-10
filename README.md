# SACHA · Drilling Performance Dashboard
## SLB · Bloque Coca-Payamino · Sinopec · WCD

---

## 🚀 Instalación y Uso Local (PC con Python)

### Paso 1 — Instalar Python
Descarga Python 3.10+ desde: https://www.python.org/downloads/
✅ Marca "Add Python to PATH" durante la instalación.

### Paso 2 — Instalar dependencias
Abre una terminal (CMD o PowerShell) en la carpeta del proyecto y ejecuta:

```bash
pip install -r requirements.txt
```

### Paso 3 — Ejecutar el dashboard
```bash
streamlit run app.py
```

El dashboard se abrirá automáticamente en tu navegador en:
**http://localhost:8501**

---

## ☁️ Deploy en Streamlit Cloud (Online, Gratis)

1. Sube esta carpeta a un repositorio de GitHub
2. Ve a https://share.streamlit.io
3. Conecta tu cuenta de GitHub
4. Selecciona el repositorio y el archivo `app.py`
5. Clic en **Deploy** — URL pública lista en ~2 minutos

---

## 📁 Estructura del proyecto

```
sacha_dashboard/
├── app.py              ← Aplicación principal Streamlit
├── requirements.txt    ← Dependencias Python
└── README.md           ← Este archivo
```

---

## ✨ Funcionalidades

| Feature | Descripción |
|---|---|
| 📊 Gráficas por Sección | 5 secciones con Net ROP, Avg ROP, Inclinación, Footage |
| 🛢 Pozo Completo | ROP ponderado + Incl. máx + Footage total |
| 📈 Comparativa | Heatmap, Box Plot, Scatter con regresión |
| 🤖 Análisis Automático | Insights automáticos por campo |
| 📋 Tabla Editable | Edición directa de datos en pantalla |
| 📤 Exportar Excel | Multi-hoja: datos, KPIs, resumen por sección |
| 📤 Exportar CSV | Por sección o datos completos |
| 🔧 Filtros | Por pozo, tipo (S/J), sección, modo inclinación |

---

## 🛠 Desarrollado por
**Napoleon Toscano Freire · WCD · SLB**  
Bloque Coca-Payamino · Sinopec · Rig SNP-127  
v10.0 · 2026
