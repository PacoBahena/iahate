# Detector de misoginia en español

`predecir(texto)` devuelve una etiqueta (`misogino` o `nomisogino`) y la probabilidad estimada de misoginia. El detector utiliza LaBSE y un SVC en CPU.

Ejecuta los comandos desde el directorio que **contiene** la carpeta `detector_misoginia/`, es decir, desde `ia_hate/` en un clon de este repositorio. Si recibiste la carpeta completa con sus artefactos, sigue los pasos 1 y 4. Si clonaste el repositorio, sigue los cuatro pasos.

## 1. Preparar el entorno

Necesitas [uv](https://docs.astral.sh/uv/getting-started/installation/). Crea el entorno del detector e instala las versiones del lockfile con este comando:

```bash
uv sync --project detector_misoginia --locked
```

El paquete usa Python 3.9.16. `uv` puede descargar ese intérprete si hace falta. El entorno se crea en `detector_misoginia/.venv/`. Los comandos del tutorial usan ese entorno directamente.

## 2. Obtener el clasificador de la tesis

Solicita al autor el archivo `r_model_svc_emb_labse.pkl`. Contiene el escalador y el clasificador entrenados. Si tienes la copia local del proyecto donde se ejecutó Learning, el original está en `models/modelos_entrenados/`. Cópialo al paquete, sustituyendo la ruta de origen por la tuya:

```bash
mkdir -p detector_misoginia/artefactos
cp /ruta/al/r_model_svc_emb_labse.pkl detector_misoginia/artefactos/
```

## 3. Descargar LaBSE

Descarga la revisión utilizada en la tesis. El comando obtiene los pesos, el tokenizador y la configuración necesarios para generar el embedding de cada texto nuevo:

```bash
uv run --project detector_misoginia --locked hf download sentence-transformers/LaBSE \
  config.json config_sentence_transformers.json modules.json sentence_bert_config.json \
  model.safetensors special_tokens_map.json tokenizer.json tokenizer_config.json vocab.txt \
  1_Pooling/config.json 2_Dense/config.json 2_Dense/model.safetensors \
  --revision 836121a0533e5664b21c7aacc5d22951f2b8b25b \
  --local-dir detector_misoginia/artefactos/LaBSE
```

La carpeta `LaBSE/` y el archivo `r_model_svc_emb_labse.pkl` deben quedar uno al lado del otro dentro de `detector_misoginia/artefactos/`. Juntos ocupan unos 1.93 GB y se distribuyen por separado del código en Git.

## 4. Probar una predicción

Con el entorno y los artefactos preparados, puedes ejecutar el detector sin conexión:

```bash
uv run --project detector_misoginia --locked --offline python - <<'PY'
from detector_misoginia import predecir

resultado = predecir("Hoy fui al mercado a comprar fruta.")
print(resultado["etiqueta"])
print(round(resultado["probabilidad_misoginia"], 4))
PY
```

La salida esperada es:

```text
nomisogino
0.1019
```

La probabilidad siempre corresponde a la clase `misogino`. La función asigna esa etiqueta cuando la probabilidad alcanza el umbral de validación, `0.5661671233834344`. La primera llamada carga los modelos y las siguientes los reutilizan dentro del mismo proceso. Un texto vacío después de la limpieza produce un `ValueError`.
