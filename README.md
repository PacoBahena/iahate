# Detección de misoginia en textos en español

Este repositorio reúne los datos consolidados, los notebooks y el detector desarrollados para la tesis de maestría de Francisco Bahena Galeana. El estudio compara once combinaciones de clasificador y representación de texto sobre dos corpus en español, MisoCorpus-2020 y Corpus RNN.

El modelo seleccionado fue una máquina de soporte vectorial (SVC) con representaciones de texto generadas por LaBSE. En los 2,137 textos del conjunto de prueba obtuvo 88.94 % de precisión y 85.24 % de exhaustividad para la clase misógina. El [reporte completo](ia_hate/doc/reporte_nb.ipynb) presenta la metodología, el desempeño por corpus y el análisis de errores.

## Flujo de los notebooks

![Flujo de los notebooks. Preprocessing genera DATA.csv y Cleaning genera CLEAN_DATA.csv. EDA y Learning leen CLEAN_DATA.csv por separado y sus resultados se integran en el reporte.](ia_hate/doc/flujo-notebooks.png)

| Notebook | Función |
|---|---|
| [Preprocessing](ia_hate/preprocessing/preprocessing_dbs.ipynb) | Asocia los textos recuperados de MisoCorpus con sus etiquetas originales y los combina con Corpus RNN. Escribe `master_data/DATA.csv`. |
| [Cleaning](ia_hate/eda/cleaning.ipynb) | Limpia los textos, revisa duplicados y resuelve etiquetas contradictorias. Escribe `master_data/CLEAN_DATA.csv`, con 10,682 textos. |
| [EDA](ia_hate/eda/eda.ipynb) | Lee `CLEAN_DATA.csv` para explorar la longitud, el vocabulario, las frecuencias, los n-gramas y los lemas por clase. |
| [Learning](ia_hate/models/Learning.ipynb) | Lee `CLEAN_DATA.csv`, compara los modelos, selecciona el modelo y su umbral en validación y evalúa su desempeño en prueba. |

## Acceso a los datos

Para reproducir el proyecto desde los datos de origen, solicita al autor los archivos fuente utilizados en la tesis. Coloca `corpus.csv`, `corpus2.csv`, `misocorpus_full.csv` y `misocorpus_public.csv` en `ia_hate/data/`. Preprocessing también consulta dos listas públicas de etiquetas de MisoCorpus. El [notebook de recuperación](ia_hate/preprocessing/etl_miso/retrieve_miso.ipynb) documenta cómo se obtuvieron los tuits mediante la API de X.

Si quieres empezar con la base ya depurada, el repositorio incluye [CLEAN_DATA.csv](ia_hate/master_data/CLEAN_DATA.csv). Puedes abrir directamente EDA o Learning. También puedes leer el reporte con sus tablas y figuras sin ejecutar los notebooks.

## Cómo ejecutar los notebooks

En un clon nuevo, entra en la carpeta `ia_hate/`, donde están `pyproject.toml` y `uv.lock`. El proyecto utiliza Python 3.9.16 y uv. Estos comandos crean el entorno, instalan las versiones del proyecto y añaden las bibliotecas de embeddings utilizadas en EDA y Learning.

```bash
uv venv --python 3.9.16
uv export --frozen --no-hashes --no-emit-project | \
  uv pip install --python .venv/bin/python --default-index https://pypi.org/simple -r - \
  gensim==4.4.0 sentence-transformers==5.1.2 transformers==4.57.1 torch==2.8.0
.venv/bin/python -m jupyterlab
```

Abre cada notebook en su carpeta para que sus rutas relativas encuentren los datos. Para reconstruir la base, ejecuta primero Preprocessing y después Cleaning. A partir de ahí puedes ejecutar EDA y Learning de forma independiente.

Para entrenar por primera vez, coloca el modelo FastText de español `cc.es.300.bin` en `models/` y activa `GENERAR_EMBEDDINGS = True` en Learning. La primera generación requiere acceso a los modelos preentrenados MiniLM y LaBSE. El notebook genera los embeddings y entrena los clasificadores.

Para reproducir las tablas de evaluación con los modelos ya entrenados, solicita al autor los archivos de `models/embeddings_learning4/` y `models/modelos_entrenados/`. Coloca también `cc.es.300.bin` en `models/`, ya que Learning comprueba su identidad al cargar los embeddings. Mantén `GENERAR_EMBEDDINGS = False` y sigue las indicaciones de la primera celda para cargar los modelos y saltar el entrenamiento.

## Producto de datos

El paquete [detector_misoginia](ia_hate/detector_misoginia/README.md) permite clasificar un texto nuevo sin ejecutar los notebooks ni disponer de los corpus. La función `predecir` devuelve la etiqueta y la probabilidad estimada de misoginia.

```python
from detector_misoginia import predecir

resultado = predecir("Hoy fui al mercado a comprar fruta.")
print(resultado["etiqueta"])
print(resultado["probabilidad_misoginia"])
```

El [tutorial del detector](ia_hate/detector_misoginia/README.md) explica cómo preparar su entorno independiente, solicitar el clasificador entrenado y descargar la versión de LaBSE utilizada en la tesis.
