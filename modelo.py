import json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupShuffleSplit

canciones = pd.read_csv("datos/mgphot_gene_values.tsv", sep="\t", quoting=3)
canciones["decada"] = canciones["year"] // 10 * 10

# dejo solo las décadas completas
canciones = canciones[canciones["decada"].between(1960, 2010)]

X = np.array([json.loads(texto) for texto in canciones["gene_values"]])
y = canciones["decada"].to_numpy()

# 80 % para aprender y 20 % para probar, sin repetir artistas entre los dos
corte = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
entreno, prueba = next(corte.split(X, y, groups=canciones["artist"]))
print("aprende con", len(entreno), "y se prueba con", len(prueba))

modelo = RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1)
modelo.fit(X[entreno], y[entreno])            # aprende: puntajes y década
predicho = modelo.predict(X[prueba])     # adivina: solo puntajes

mas_comun = pd.Series(y[entreno]).mode()[0]
print("siempre", mas_comun, ":", round(100 * (y[prueba] == mas_comun).mean(), 1), "%")
print("modelo:", round(100 * (y[prueba] == predicho).mean(), 1), "%")

# de cada década real, qué dijo el modelo (en %)
tabla = pd.crosstab(y[prueba], predicho, normalize="index") * 100
tabla.index.name = "real"
tabla.columns.name = "dijo"
print(tabla.round(0).astype(int))

# cuántas veces acierta o se pasa por una sola década
distancia = np.abs(y[prueba] - predicho)
print("acierta o le erra por una:", round(100 * (distancia <= 10).mean(), 1), "%")