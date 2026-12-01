"""Detector local de misoginia en español basado en SVC y LaBSE."""

import pickle
import re
from functools import lru_cache
from pathlib import Path

import emoji

__all__ = ["predecir"]

_UMBRAL = 0.5661671233834344
_ARTEFACTOS = Path(__file__).resolve().parent / "artefactos"
_MODELO = _ARTEFACTOS / "r_model_svc_emb_labse.pkl"


def _limpiar(texto: str) -> str:
    # Mismo orden que la transformación de feature a text en Cleaning.
    texto = re.sub(r"\.$", "", texto.lower())
    texto = re.sub(r"\n+", " ", texto).replace('"', "")
    texto = re.sub(r"(?<!\S)q(?=\s|$)", "que", texto)
    texto = re.sub(r"(?<!\S)d(?=\s|$)", "de", texto)
    texto = emoji.replace_emoji(texto.replace("\xa0", " ").strip(), replace=" ")
    texto = re.sub(r"https?://\S+|www\.\S+", "", texto)
    return " ".join(texto.split())


@lru_cache(maxsize=1)
def _cargar_modelos():
    from sentence_transformers import SentenceTransformer

    with _MODELO.open("rb") as archivo:
        clasificador = pickle.load(archivo)["modelo"].best_estimator_
    labse = SentenceTransformer(
        str(_ARTEFACTOS / "LaBSE"),
        device="cpu", local_files_only=True,
    )
    return labse, clasificador


def predecir(texto: str) -> dict:
    """Devuelve la etiqueta y la probabilidad de misoginia de un texto."""
    if not isinstance(texto, str):
        raise TypeError("Se esperaba un texto de tipo str.")
    limpio = _limpiar(texto)
    if not limpio:
        raise ValueError("El texto quedó vacío después de la limpieza.")

    labse, clasificador = _cargar_modelos()
    vector = labse.encode([limpio], convert_to_numpy=True, show_progress_bar=False)
    columna = list(clasificador.classes_).index("misogino")
    probabilidad = float(clasificador.predict_proba(vector)[0, columna])
    return {
        "etiqueta": "misogino" if probabilidad >= _UMBRAL else "nomisogino",
        "probabilidad_misoginia": probabilidad,
    }
