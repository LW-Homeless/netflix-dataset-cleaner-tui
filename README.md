# Clean Netflix Dataset
 
Aplicación de terminal (TUI) construida con [Textual](https://textual.textualize.io/) que ejecuta un proceso **ETL (Extract, Transform, Load)** sobre el dataset público `netflix_titles.csv`, usando **pandas** para el procesamiento de datos.
 
Permite explorar el dataset original, revisar su calidad (nulos, tipos de datos, muestras) y ejecutar un pipeline de limpieza completo desde una interfaz interactiva en consola, sin necesidad de notebooks ni scripts sueltos.
 
> Basado en el proyecto [**Clean the Netflix Dataset**](https://roadmap.sh/projects/cleaning-netflix-dataset) de roadmap.sh. El desafío original propone resolverlo en un Jupyter Notebook; esta implementación va un paso más allá y lo convierte en una aplicación interactiva de terminal (TUI).
 
## Requisitos del proyecto (roadmap.sh)
 
Esta implementación cubre los requisitos originales del challenge:
 
- [x] Cargar el dataset de Netflix descargado de Kaggle.
- [x] Inspeccionar el DataFrame (equivalente a `.info()`, `.describe()`, `.head()`) mediante los paneles de la TUI.
- [x] Identificar y tratar valores faltantes columna por columna.
- [x] Corregir columnas de tipo mixto (`duration`, ej. `"90 min"`).
- [x] Parsear columnas de fecha a `datetime` (`date_added`).
- [x] Exportar el DataFrame limpio a un nuevo archivo CSV.

## Video demostración
![Demo de la aplicación](https://github.com/LW-Homeless/netflix-dataset-cleaner-tui/blob/main/ETL-csv.gif?raw=true)
## Características
 
- **Panel de información**: resumen de columnas, tipos de datos y conteo de no-nulos (equivalente a `.info()`).
- **Panel de valores nulos**: cantidad de valores faltantes por columna.
- **Vista Head/Tail**: primeras y últimas filas del dataset en una tabla interactiva (equivalente a `.head()` / `.tail()`).
- **Log de proceso**: registro en tiempo real de cada paso del pipeline ETL.
- **Pipeline ETL** que:
  - Elimina columnas innecesarias (`cast`, `description`).
  - Limpia espacios en blanco en columnas de texto.
  - Convierte `date_added` a formato de fecha (`datetime`).
  - Divide la columna `duration` en un valor numérico y su unidad (min / season / seasons).
  - Reemplaza valores nulos en `director` y `country` por `"sin informacion"`.
  - Calcula el porcentaje de nulos por columna y elimina aquellas filas con menos del 0.10% de nulos.
  - Guarda el resultado como un nuevo archivo CSV limpio.
- Soporta re-ejecución del proceso recargando el dataset original antes de correr el ETL nuevamente.
 
## Requisitos
 
- Python 3.10+
- [Textual](https://textual.textualize.io/)
- [pandas](https://pandas.pydata.org/)
## Instalación
 
```bash
git clone https://github.com/LW-Homeless/clean-netflix-dataset.git
cd Clean-Netflix-Dataset
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
 
## Uso
 
```bash
python app.py
```
 
Dentro de la aplicación:
 
| Tecla | Acción                                 |
|-------|-----------------------------------------|
| `t`   | Ejecutar el proceso ETL                 |
| `q`   | Salir de la aplicación (Ctrl+q)                  |
 
Al presionar `t` se lanza el pipeline de limpieza (`action_launch_process`). Si el proceso ya se había ejecutado antes, el dataset original se recarga automáticamente antes de volver a correr el ETL.
 
## Dataset
 
Este proyecto utiliza el dataset público **Netflix Movies and Series** (`netflix_titles.csv`), disponible en [Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows).
 
## Tecnologías
 
- **Python**
- **Textual** — framework para interfaces de terminal (TUI), en reemplazo del Jupyter Notebook sugerido por el proyecto original
- **pandas** — procesamiento y limpieza de datos
## Proyecto original
 
- 🔗 [Clean the Netflix Dataset — roadmap.sh](https://roadmap.sh/projects/cleaning-netflix-dataset)
