# MCDI517 · Certificación en Ciencia de Datos

## Entorno Python

Desde la raíz del repositorio, en macOS o Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ipykernel install --user --name mcdi517 --display-name "Python (MCDI517 .venv)"
```

En Windows PowerShell:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m ipykernel install --user --name mcdi517 --display-name "Python (MCDI517 .venv)"
```

En el editor, seleccionar el kernel **Python (MCDI517 .venv)** para abrir
`sumativas/S1/notebooks/MCDI517_S1_Grupo2_HMDA.ipynb`.
Para ejecutar y guardar sus resultados desde la terminal con el entorno activo:

```bash
python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=mcdi517 sumativas/S1/notebooks/MCDI517_S1_Grupo2_HMDA.ipynb
```

El notebook contiene celdas `TODO`: su ejecución verifica el código disponible,
y descarga automáticamente HMDA 2023/2024 (Delaware, acciones 1–3).
Los CSV y sus metadatos se conservan en `data/raw/`, excluido de Git.
Las siguientes ejecuciones validan y reutilizan la caché; la procedencia queda
en `outputs/tables/hmda_sources.csv`. Requiere conexión en la primera ejecución.
El resto del análisis marcado `TODO` sigue pendiente.
El entorno se verificó con Python 3.10 en macOS; Windows y Linux no se probaron.
