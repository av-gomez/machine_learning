# Integrantes: Amanda Valery Gomez Flores (20212030) y Jhanela Luz Carhuaz Fuster (20205860)
"""Piloto: detectar pérdida de bosque 2021-2025 por celda de 1 ha. Entrena en Alto Mayo y explora Puno."""
import json, warnings
from pathlib import Path
import numpy as np, pandas as pd
from PIL import Image
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, f1_score, precision_score, recall_score
from sklearn.model_selection import GridSearchCV, GroupKFold, KFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
warnings.filterwarnings("ignore")

AQUI = Path(__file__).parent
MAPAS = Path("C:/Users/BYA/Documents/proyecto/datos/recortes")
K, BLOQUE, SEMILLA = 11, 20, 2026          # 11 px = 1 ha; bloques de 20 x 20 celdas = unos 2 km


def agrupar(m, f=np.mean):
    ny, nx = m.shape[0] // K, m.shape[1] // K
    return f(m[:ny*K, :nx*K].reshape(ny, K, nx, K), axis=(1, 3))


def tabla(zona):
    leer = lambda n: np.array(Image.open(MAPAS / zona / f"{n}.tif"))
    bosque = leer("jrc_bosque2020") == 1
    perdida = lambda n: agrupar(((leer(n) >= 21) & (leer(n) <= 25) & bosque).astype("float32"))
    d, idx = {}, {}
    for anio in (2020, 2025):
        z = np.load(AQUI / "datos" / f"{zona}_{anio}.npz")
        b = {n: np.repeat(np.repeat(z["x"][i], 2, 0), 2, 1) for i, n in enumerate(z["bandas"])}
        r = lambda p, q: (b[p] - b[q]) / np.maximum(b[p] + b[q], 1e-3)
        b |= {"NDVI": r("B08", "B04"), "NDMI": r("B8A", "B11"), "NBR": r("B8A", "B12")}
        for n, m in b.items():
            d[f"{n}_{anio}"] = agrupar(m, np.nanmean)
            if n in ("NDVI", "NBR", "B04"): d[f"{n}_min_max_{anio}"] = agrupar(m, np.nanmax) - agrupar(m, np.nanmin)
    for n in [c[:-5] for c in d if c.endswith("_2020")]: d[f"{n}_cambio"] = d[f"{n}_2025"] - d[f"{n}_2020"]
    d["altura"] = agrupar(np.where(leer("altura2020") == 255, 0, leer("altura2020")).astype("float32"))
    d["arboles"] = agrupar((leer("worldcover2020") == 10).astype("float32"))
    d["bosque"] = agrupar(bosque.astype("float32"))
    fila, col = np.indices(d["bosque"].shape)
    predictores = list(d)
    d |= {"fila": fila, "col": col, "bloque": (fila // BLOQUE) * 1000 + col // BLOQUE,
          "hansen": perdida("hansen_perdida"), "glads2": perdida("alertas_perdida")}
    t = pd.DataFrame({k: v.ravel() for k, v in d.items()})
    t = t[t["bosque"] >= .5].dropna().reset_index(drop=True)
    t["y"] = (t["hansen"] >= .25).astype(int)
    return t, predictores


am, X = tabla("altomayo")
rng = np.random.default_rng(SEMILLA)
bloques = np.sort(am["bloque"].unique())
prueba = am["bloque"].isin(rng.choice(bloques, round(.25 * len(bloques)), replace=False))
tr, te = am[~prueba], am[prueba]
print(f"Predictores {len(X)} | entrenamiento {len(tr)} ({tr.y.mean():.1%}) | prueba {len(te)} ({te.y.mean():.1%}) | bloques {len(bloques)}")

cv = list(GroupKFold(5).split(tr, tr.y, tr.bloque))
modelos = {
    "Lasso logit": (make_pipeline(StandardScaler(), LogisticRegression(l1_ratio=1, solver="liblinear", class_weight="balanced", random_state=SEMILLA)),
                    {"logisticregression__C": [.003, .01, .1, 1]}),
    "Random Forest": (RandomForestClassifier(300, class_weight="balanced_subsample", n_jobs=4, random_state=SEMILLA),
                      {"min_samples_leaf": [3, 10], "max_features": ["sqrt", .3]}),
    "Boosting": (HistGradientBoostingClassifier(class_weight="balanced", early_stopping=False, random_state=SEMILLA),
                 {"learning_rate": [.03, .1], "max_iter": [150], "max_leaf_nodes": [7, 15]}),
}


def medir(y, pred, prob=None):
    return {"recall": recall_score(y, pred), "precision": precision_score(y, pred, zero_division=0), "F1": f1_score(y, pred),
            "AUC-PR": average_precision_score(y, prob) if prob is not None else np.nan}


def mejor_corte(y, p):
    c = np.arange(.05, .96, .01)
    return c[np.argmax([f1_score(y, p >= k) for k in c])]


puno = {z: tabla(z)[0] for z in ("sandia", "carabaya")}
filas, azar, final = {}, {}, {}
for nombre, (m, g) in modelos.items():
    b = GridSearchCV(m, g, cv=cv, scoring="average_precision").fit(tr[X], tr.y)
    p = cross_val_predict(b.best_estimator_, tr[X], tr.y, cv=cv, method="predict_proba")[:, 1]
    pa = cross_val_predict(b.best_estimator_, tr[X], tr.y, cv=KFold(5, shuffle=True, random_state=SEMILLA), method="predict_proba")[:, 1]
    corte = mejor_corte(tr.y, p)                       # el corte se elige en entrenamiento, no en prueba
    azar[nombre] = {"AUC-PR al azar": average_precision_score(tr.y, pa), "AUC-PR por bloques": average_precision_score(tr.y, p)}
    q = b.predict_proba(te[X])[:, 1]
    filas[nombre] = medir(te.y, q >= corte, q)
    final[nombre] = (b.best_estimator_, corte)
    print(nombre, b.best_params_, f"corte {corte:.2f}", flush=True)
    for z, t in puno.items():
        qz = b.predict_proba(t[X])[:, 1]; filas[f"{nombre} en {z}"] = medir(t.y, qz >= corte, qz)

base = {"Regla: NDVI cae 0.2 o más": lambda t: t["NDVI_cambio"] <= -.2, "Alertas GLAD-S2": lambda t: t["glads2"] >= .25}
for n, f in base.items():
    filas[n] = medir(te.y, f(te))
    for z, t in puno.items(): filas[f"{n} en {z}"] = medir(t.y, f(t))
filas["Marcar todo como pérdida"] = medir(te.y, np.ones(len(te)), np.full(len(te), .5))

R = pd.DataFrame(filas).T.round(3); A = pd.DataFrame(azar).T.round(3)
print("\n", R.to_string(), "\n\n", A.to_string())
rf, corte = final["Random Forest"]
imp = pd.Series(rf.feature_importances_, X).sort_values(ascending=False).head(8).round(3); print("\n", imp.to_string())

# Estabilidad: ¿cambia el resultado según los bloques que tocan en prueba?
F = []
for s in range(8):
    e = am["bloque"].isin(np.random.default_rng(s).choice(bloques, round(.25 * len(bloques)), replace=False))
    for n, (m, c) in final.items():
        q = m.fit(am[~e][X], am[~e].y).predict_proba(am[e][X])[:, 1]; F.append((n, f1_score(am[e].y, q >= c)))
    for n, f in base.items(): F.append((n, f1_score(am[e].y, f(am[e]))))
S = pd.DataFrame(F, columns=["modelo", "F1"]).groupby("modelo").F1.agg(["mean", "std", "min", "max"]).round(3)
print("\n", S.to_string())

# Muestra para revisar a mano: bloques de prueba, sin mostrar la etiqueta ni la predicción
te = te.assign(p=rf.fit(tr[X], tr.y).predict_proba(te[X])[:, 1]); te["m"] = te.p >= corte
te["grupo"] = te.y.astype(str) + te.m.astype(int).astype(str)
mu = te.groupby("grupo", group_keys=False)[te.columns.tolist()].apply(lambda g: g.sample(min(50, len(g)), random_state=SEMILLA))
print("\nGrupos en prueba (Hansen, modelo):", te.grupo.value_counts().to_dict())
lon = -77.2 + (mu.col + .5) * K / 12000; lat = -5.75 - (mu.fila + .5) * K / 12000
salida = pd.DataFrame({"fila": mu.fila, "col": mu.col, "lon": lon.round(6), "lat": lat.round(6), "grupo": mu.grupo}).sample(frac=1, random_state=SEMILLA)
salida.insert(0, "id", range(1, len(salida) + 1))
salida[["id", "grupo"]].assign(peso=salida.grupo.map(te.grupo.value_counts() / mu.grupo.value_counts())).to_csv(AQUI / "datos/clave_no_mirar.csv", index=False)
salida.drop(columns="grupo").assign(deforestada_1_0="", comentario="").to_csv(AQUI / "muestra_para_etiquetar.csv", index=False)
R.to_csv(AQUI / "resultados.csv"); S.to_csv(AQUI / "estabilidad.csv"); A.to_csv(AQUI / "validacion_azar_vs_bloques.csv")
