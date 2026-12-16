"""Transcribe videos de clase en local. Uso:
python transcribir.py MODELO CARPETA_SALIDA VIDEO [VIDEO...] [--desde SEG --hasta SEG]
Escribe NOMBRE.txt con una línea por segmento: [h:mm:ss] texto. Se salta lo ya terminado.
"""
import argparse, subprocess, sys, time, wave
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from faster_whisper import BatchedInferencePipeline, WhisperModel

sys.stdout.reconfigure(encoding="utf-8")
p = argparse.ArgumentParser()
p.add_argument("modelo"); p.add_argument("salida"); p.add_argument("videos", nargs="+")
p.add_argument("--desde", type=int, default=0); p.add_argument("--hasta", type=int)
a = p.parse_args()

PISTA = ("Clase de machine learning en español, PUCP. Overfitting, regularización, Lasso, Ridge, "
         "cross-validation, bootstrap, Random Forest, boosting, XGBoost, redes neuronales, "
         "ENAHO, Python, Chacra Clara, café, cacao, deforestación.")
salida = Path(a.salida); salida.mkdir(parents=True, exist_ok=True)
modelo = BatchedInferencePipeline(WhisperModel(a.modelo, device="cpu", compute_type="int8", cpu_threads=4))

def hms(s):
    s = int(s) + a.desde
    return f"{s//3600}:{s%3600//60:02d}:{s%60:02d}"

for v in map(Path, a.videos):
    sufijo = f"_{a.desde}-{a.hasta}" if a.hasta else ""
    txt = salida / f"{v.stem}{sufijo}.txt"
    if txt.exists():
        print("ya estaba", txt.name, flush=True); continue
    wav = salida / f"{v.stem}{sufijo}.wav"
    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-ss", str(a.desde)]
    if a.hasta: cmd += ["-t", str(a.hasta - a.desde)]
    subprocess.run(cmd + ["-i", str(v), "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
    t = time.time()
    with wave.open(str(wav)) as w:
        audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, info = modelo.transcribe(audio, language="es", batch_size=8, initial_prompt=PISTA)
    parcial = txt.with_suffix(".parcial")
    with open(parcial, "w", encoding="utf-8") as f:
        for s in segs:
            f.write(f"[{hms(s.start)}] {s.text.strip()}\n"); f.flush()
    parcial.replace(txt); wav.unlink()
    d = time.time() - t
    print(f"{txt.name}: {info.duration/60:.0f} min de audio en {d/60:.1f} min ({info.duration/d:.1f}x)", flush=True)
