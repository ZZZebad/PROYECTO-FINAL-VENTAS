# Sistema de Análisis de Ventas - Megamedia 📊

Este proyecto es una herramienta de ingeniería desarrollada en Python para la automatización del procesamiento de datos de ventas. El objetivo es transformar datos brutos en reportes estructurados listos para la toma de decisiones.

## 🛠️ Tecnologías Utilizadas
* **Lenguaje:** Python 3.14
* **Librería de Análisis:** Pandas (para manipulación de DataFrames)
* **Control de Versiones:** Git & GitHub

## 📈 Lógica de Negocio
El script `analisis.py` realiza las siguientes operaciones:
1. **Estructuración:** Conversión de diccionarios de datos a objetos DataFrame.
2. **Cálculo de Subtotales:** Multiplicación de precio unitario por cantidad.
3. **Auditoría:** Generación de un reporte limpio en consola para validación rápida.

## 🚀 Instalación y Uso
Para replicar este entorno de análisis, clona el repositorio y ejecuta:

```bash
# Instalar dependencias necesarias
python -m pip install -r requirements.txt

# Ejecutar el análisis
python analisis.py

