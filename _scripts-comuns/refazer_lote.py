# -*- coding: utf-8 -*-
"""Remonta vários vídeos ao mesmo tempo (refazer_video.py usa uma pasta de marca só; aqui cada vídeo ganha a sua cópia).
O título e o nome do arquivo vêm do lote: python refazer_lote.py lote.json [processos]
lote.json: [["Pasta-da-Rotina", "Título da abertura", "slug"], ...]. Copia os .mp4 prontos para a pasta da rotina."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)


def montar(item):
    rotina, titulo, slug = item
    inicio, scripts = time.time(), os.path.join(RAIZ, rotina, "scripts")
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(os.path.join(AQUI, "refazer_video.py"), tmp)
        shutil.copytree(os.path.join(AQUI, "pipeline-video"), os.path.join(tmp, "pipeline-video"), ignore=shutil.ignore_patterns("musica_fonte*", "__pycache__"))
        r = subprocess.run([sys.executable, "-X", "utf8", os.path.join(tmp, "refazer_video.py"), scripts, titulo, slug], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        return f"FALHA {rotina}: {r.stderr[-600:]}"
    for tipo in ("com", "sem"):
        nome = f"video-{slug}-{tipo}-legenda.mp4"
        shutil.copy2(os.path.join(scripts, "entrega", nome), os.path.join(RAIZ, rotina, nome))
    shutil.rmtree(os.path.join(scripts, "output", "clips"), ignore_errors=True)
    return f"ok {rotina} ({time.time() - inicio:.0f}s)"


if __name__ == "__main__":
    lote = json.load(open(sys.argv[1], encoding="utf-8"))
    with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 3) as ex:
        for res in ex.map(montar, lote):
            print(res, flush=True)
