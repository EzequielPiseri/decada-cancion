import json
import pandas as pd

canciones = pd.read_csv("datos/mgphot_gene_values.tsv", sep="\t", quoting=3)
canciones["decada"] = canciones["year"] // 10 * 10
canciones = canciones[canciones["decada"].between(1960, 2010)]
nombres = pd.read_csv("datos/mgphot_genes.tsv", sep="\t").sort_values("gene_id")["name"]

tabla = pd.DataFrame([json.loads(t) for t in canciones["gene_values"]], columns=list(nombres))
medias = tabla.groupby(canciones["decada"].to_numpy()).mean()

# cuánto se aparta cada década del promedio de todas
perfil = (medias - medias.mean()) / tabla.std()

for decada, fila in perfil.iterrows():
    print("\n", decada)
    for rasgo in fila.abs().nlargest(5).index:
        print(f"   {fila[rasgo]:+.2f}  {rasgo}")

print("\nqué tan particular es cada década:")
print((perfil ** 2).mean(axis=1).pow(0.5).round(2))