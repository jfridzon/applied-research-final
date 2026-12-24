# Data

## De dónde sale

- **Dataset:** [ChatGPT reviews (daily updated)](https://www.kaggle.com/datasets/ashishkumarak/chatgpt-reviews-daily-updated), de Ashish Kumar, en Kaggle
- **Licencia:** CC BY-NC-SA 4.0. Se puede usar para la clase, dando crédito.
- **Versión que usamos:** reseñas hasta el 23 de diciembre de 2026. El dataset se actualiza, así que el código corta en esa fecha.

El archivo original trae nombres de usuario y pesa más de 160 MB, así que **no se sube**.

## Archivos

| Archivo | Qué es |
|---|---|
| `revision.md` | Qué trae la data y qué problemas tiene |
| `para-clasificar.csv` | 951 reseñas, solo con id y texto |
| `clave.csv` | Fecha, estrellas y grupo de cada una. **No se abre hasta terminar de clasificar** |

## Cómo volver a correr todo

1. Baja el ZIP de Kaggle (pide cuenta gratis) y descomprímelo.
2. Pon `chatgpt_reviews.csv` en `data/raw/`. Git ignora esa carpeta.
3. `pip install pandas`
4. `python analisis/piloto.py data/raw/chatgpt_reviews.csv`

Tarda unos segundos. Si bajas una versión más nueva, algún número puede cambiar un poco.
