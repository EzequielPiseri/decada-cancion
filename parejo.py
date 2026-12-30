import json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupShuffleSplit

canciones = pd.read_csv("datos/mgphot_gene_values.tsv", sep="\t", quoting=3)
canciones["decada"] = canciones["year"] // 10 * 10
canciones = canciones[canciones["decada"].between(1960, 2010)]
X = np.array([json.loads(texto) for texto in canciones["gene_values"]])
y = canciones["decada"].to_numpy()

aciertos = []
cortes = GroupShuffleSplit(n_splits=10, test_size=0.2, random_state=42)
for entreno, prueba in cortes.split(X, y, groups=canciones["artist"]):
    # misma cantidad de canciones de cada década para aprender
    decadas = pd.Series(y[entreno], index=entreno)
    n = decadas.value_counts().min()
    parejo = decadas.groupby(decadas).sample(n, random_state=42).index

    modelo = RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1)
    modelo.fit(X[parejo], y[parejo])
    bien = modelo.predict(X[prueba]) == y[prueba]
    aciertos.append(pd.Series(bien).groupby(y[prueba]).mean() * 100)
    print("corte", len(aciertos), "con", n, "por década")

aciertos = pd.DataFrame(aciertos)
print(aciertos.agg(["mean", "min", "max"]).round(0).astype(int))
print("promedio de las 6 décadas:", round(aciertos.mean().mean(), 1), "%")