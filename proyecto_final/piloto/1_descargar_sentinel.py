# Integrantes: Amanda Valery Gomez Flores (20212030) y Jhanela Luz Carhuaz Fuster (20205860)
"""Descarga las bandas de Sentinel-2 (junio a octubre de 2020 y de 2025) y guarda la mediana sin nubes.
Fuente: Microsoft Planetary Computer, gratis y sin clave. Salida: datos/<zona>_<año>.npz"""
import io, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import requests

ZONAS = {"altomayo": [-77.2, -5.95, -77.0, -5.75],
         "sandia": [-69.25, -14.3, -69.05, -14.1],
         "carabaya": [-70.48, -13.5, -70.33, -13.35]}
BANDAS = ["B02", "B03", "B04", "B05", "B08", "B8A", "B11", "B12"]
API = "https://planetarycomputer.microsoft.com/api"
MAX_ESCENAS = 12
SALIDA = Path(__file__).parent / "datos"


def buscar(bbox, anio):
    r = requests.post(f"{API}/stac/v1/search", timeout=60, json={
        "collections": ["sentinel-2-l2a"], "bbox": bbox, "limit": 100,
        "datetime": f"{anio}-06-01T00:00:00Z/{anio}-10-31T23:59:59Z", "query": {"eo:cloud_cover": {"lt": 50}}})
    r.raise_for_status()
    escenas = sorted(r.json()["features"], key=lambda f: f["properties"]["eo:cloud_cover"])
    return escenas[:MAX_ESCENAS]


def bajar(escena, bbox, n):
    """Lee la ventana de la zona (unos 18 m por píxel) y anula nubes, sombras y píxeles sin dato."""
    url = f"{API}/data/v1/item/bbox/{','.join(map(str, bbox))}/{n}x{n}.npy"
    params = [("collection", "sentinel-2-l2a"), ("item", escena["id"]), ("asset_as_band", "true"), ("resampling", "nearest")]
    params += [("assets", b) for b in BANDAS + ["SCL"]]
    for intento in range(4):
        try:
            r = requests.get(url, params=params, timeout=180); r.raise_for_status(); break
        except requests.RequestException:
            if intento == 3: raise
            time.sleep(5 * (intento + 1))
    a = np.load(io.BytesIO(r.content))
    # Desde el procesamiento 04.00 la reflectancia trae un desfase de +1000
    desfase = 1000 if float(escena["properties"]["s2:processing_baseline"]) >= 4 else 0
    x = (a[:8].astype("float32") - desfase) / 10000
    valido = np.isin(a[8], [4, 5, 6, 7]) & (a[9] > 0)
    x[:, ~valido] = np.nan
    return x


for zona, bbox in ZONAS.items():
    n = 1200 if zona != "carabaya" else 900
    for anio in (2020, 2025):
        ruta = SALIDA / f"{zona}_{anio}.npz"
        if ruta.exists(): continue
        escenas = buscar(bbox, anio)
        with ThreadPoolExecutor(4) as ex:
            pila = np.stack(list(ex.map(lambda e: bajar(e, bbox, n), escenas)))
        n_obs = np.isfinite(pila[:, 0]).sum(0)
        with np.errstate(all="ignore"):
            mediana = np.concatenate([np.nanmedian(pila[:, :, i:i+100], axis=0) for i in range(0, n, 100)], axis=1)
        np.savez_compressed(ruta, x=mediana, n_obs=n_obs.astype("uint8"), bandas=BANDAS)
        print(zona, anio, f"{len(escenas)} escenas; sin dato {np.isnan(mediana[0]).mean():.1%}; "
              f"mediana rojo {np.nanmedian(mediana[2]):.3f}, infrarrojo {np.nanmedian(mediana[4]):.3f}", flush=True)
