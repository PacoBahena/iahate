# Datos de origen

Para reproducir la preparación desde los datos de origen, solicita al autor de la tesis los archivos fuente utilizados y colócalos en esta carpeta. El [notebook de preprocesamiento](../preprocessing/preprocessing_dbs.ipynb) lee los siguientes archivos.

| Corpus | Archivo | Uso en el proyecto |
|---|---|---|
| Corpus RNN | `corpus.csv` | Textos y etiquetas originales que se incorporan a la base consolidada después de excluir los textos de una sola palabra. |
| Corpus RNN | `corpus2.csv` | El notebook compara su número de registros con el de `corpus.csv`. |
| MisoCorpus-2020 | `misocorpus_full.csv` | Textos recuperados mediante la API de X y sus identificadores. |
| MisoCorpus-2020 | `misocorpus_public.csv` | Anotaciones originales que se asocian a los textos recuperados mediante el identificador del tuit. |

Corpus RNN reúne textos procedentes de letras de canciones, refranes, documentos de la web y generación mediante una red recurrente. [Aldana-Bobadilla et al. (2021)](https://doi.org/10.3390/app112110467).

Para MisoCorpus-2020, el notebook complementa el CSV de anotaciones con las dos listas originales de tuits misóginos y no misóginos. De los 4,684 textos recuperados, se verificó la etiqueta de 4,291. [García-Díaz et al. (2021)](https://doi.org/10.1016/j.future.2020.08.032). [Archivos de anotación utilizados](https://github.com/NLP-UMUTeam/Spanish-MisoCorpus-2020/tree/1ce04a5ca81e5258d07c8d5059648207624f32bd/corpus).

Para comenzar desde las bases consolidadas, el repositorio incluye [DATA.csv](../master_data/DATA.csv) y [CLEAN_DATA.csv](../master_data/CLEAN_DATA.csv).
