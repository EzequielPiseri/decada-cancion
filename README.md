# ¿Se puede adivinar la década de una canción?

*Proyecto 6 de mi serie de 10 proyectos de datos.*

Entrené un modelo que mira 58 rasgos de una canción (instrumentos, voz, ritmo, letra) y dice de qué década es, sin saber el título ni el artista. Acierta el 59,3 %. Adivinando al azar sería el 16,7 %.

![¿De qué década es esta canción?](img/decada.png)

## Resultados

De cada 100 canciones de una década, cuántas acierta. Promedio, mínimo y máximo de 10 pruebas:

| | 1960 | 1970 | 1980 | 1990 | 2000 | 2010 |
|---|---|---|---|---|---|---|
| **Promedio** | **81** | **54** | **60** | **43** | **50** | **67** |
| Mínimo | 76 | 50 | 55 | 38 | 46 | 64 |
| Máximo | 85 | 55 | 66 | 46 | 52 | 72 |

## Qué delata a cada década

Los rasgos que más la separan del promedio de las seis:

| Década | Rasgos |
|---|---|
| 1960 | Mucho sonido acústico y casi nada de sintetizador |
| 1970 | Pocos sonidos sintéticos y más peso de los arreglos |
| 1980 | Sintetizador, voces más agudas y guitarra con distorsión |
| 1990 | Batería electrónica y menos sonido acústico |
| 2000 | Menos vientos y menos peso de los arreglos |
| 2010 | Letras explícitas y batería electrónica |

**¿Por qué cuestan tanto los 90?** Son la década más parecida al promedio de todas: se apartan 0,14, contra 0,35 de los 60. Es una pista y no una prueba, porque son solo seis décadas y las del medio tienen vecinas de los dos lados con las que confundirse.

## Dos trampas que evité

**Los artistas.** Si un artista tiene canciones para aprender y también para probar, el modelo puede reconocerlo a él en vez de a la década. Por eso cada artista va entero de un solo lado.

**La cantidad de canciones.** En la primera versión los 90 acertaban apenas el 27 %. Parte del problema era que tenían menos canciones. Al aprender con la misma cantidad de cada década subieron al 43 %, y siguieron últimos.

## El método

1. Me quedo con las seis décadas completas, de 1960 a 2019: 19.177 canciones.
2. Separo un 20 % de los artistas para probar.
3. Entreno un bosque aleatorio: 300 árboles de decisión que votan.
4. Repito todo con 10 separaciones distintas y promedio.

## Limitaciones

- Son éxitos del ranking Billboard Hot 100, así que refleja el gusto de Estados Unidos y no toda la música.
- El año es el de entrada al ranking, no siempre el de grabación.
- Los rasgos los puntuaron personas, y algunos dependen de su criterio.
- Las colaboraciones ("X feat. Y") cuentan como un artista distinto.
- El archivo trae 21.299 canciones y el paper anuncia 21.320. No sé a qué se debe la diferencia.

## Cómo correrlo

Bajá `mgphot_gene_values.tsv` y `mgphot_genes.tsv` de [Zenodo](https://zenodo.org/records/15372063) y guardalos en una carpeta `datos`. No están en el repositorio porque su licencia no permite compartir versiones modificadas ni el uso comercial.

```bash
python -m venv .venv
.venv\Scripts\activate          # en Mac o Linux: source .venv/bin/activate
pip install -r requirements.txt
python modelo.py                # primera versión
python parejo.py                # versión final
python rasgos.py                # qué delata a cada década
```

## Datos

Oramas, S., Gouyon, F., Hogan, S., Landau, C. y Ehmann, A. (2025). *MGPHot: A Dataset of Musicological Annotations for Popular Music (1958-2022)*. Transactions of the International Society for Music Information Retrieval, 8(1). [DOI: 10.5334/tismir.236](https://doi.org/10.5334/tismir.236). Licencia CC BY-NC-ND 4.0.
