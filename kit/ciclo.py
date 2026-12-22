"""ciclo: o relógio do teste. Anota cada teste de verdade e avisa quando você passou tempo demais sem testar.

O arquivo do ciclo fica na pasta onde você está (.ciclo.json). O relógio entra por parâmetro para o teste ser exato.
"""
import json
import time
from pathlib import Path

ARQUIVO = ".ciclo.json"
RESULTADOS = {"bom": "bom", "ruim": "ruim", "quebrou": "quebrou"}
LIMITE_MIN = 10


class ErroDeUso(Exception):
    pass


def comecar(meta, pasta=".", agora=None):
    meta = (meta or "").strip()
    if not meta:
        raise ErroDeUso("diga em uma frase o que você quer ver funcionando")
    arq = Path(pasta) / ARQUIVO
    if arq.exists():
        raise ErroDeUso(f"já existe um ciclo nesta pasta ({ARQUIVO}); use `ciclo ver`, ou mude de pasta")
    d = {"meta": meta, "inicio": agora if agora is not None else time.time(), "testes": []}
    arq.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    return d


def abrir(pasta="."):
    arq = Path(pasta) / ARQUIVO
    if not arq.exists():
        raise ErroDeUso('nenhum ciclo nesta pasta; comece com: ciclo comeca "o que quero ver funcionando"')
    return json.loads(arq.read_text(encoding="utf-8"))


def testar(resultado, nota, pasta=".", agora=None):
    if resultado not in RESULTADOS:
        raise ErroDeUso("o resultado é bom, ruim ou quebrou")
    d = abrir(pasta)
    d["testes"].append({"quando": agora if agora is not None else time.time(),
                        "resultado": resultado, "nota": (nota or "").strip()})
    (Path(pasta) / ARQUIVO).write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    return d


def resumo(d, agora=None, limite=LIMITE_MIN):
    agora = agora if agora is not None else time.time()
    marcos = [d["inicio"]] + [t["quando"] for t in d["testes"]]
    esperas = [(b - a) / 60 for a, b in zip(marcos, marcos[1:])]
    sem_testar = (agora - marcos[-1]) / 60
    seguidos = 0
    for t in reversed(d["testes"]):
        if t["resultado"] != "quebrou":
            break
        seguidos += 1
    bons = [i for i, t in enumerate(d["testes"], 1) if t["resultado"] == "bom"]
    if seguidos >= 2:
        volta = f"volte ao teste {bons[-1]}, o último que ficou bom" if bons else "comece de novo com um pedido menor"
        conselho = f"Quebrou {seguidos} vezes seguidas. Jogue esta versão fora e {volta}."
    elif sem_testar > limite:
        conselho = f"Você está há {sem_testar:.0f} min sem testar. Pare de pedir e abra o que já existe."
    elif not d["testes"]:
        conselho = "Peça a menor versão que dá para abrir e teste."
    elif d["testes"][-1]["resultado"] == "bom":
        conselho = "Guarde uma cópia desta versão e peça UMA mudança."
    else:
        conselho = "Mostre o que ficou errado (print ou vídeo curto) e peça só esse conserto."
    return {"meta": d["meta"], "testes": len(d["testes"]),
            "media_min": round(sum(esperas) / len(esperas), 1) if esperas else None,
            "maior_min": round(max(esperas), 1) if esperas else None,
            "sem_testar_min": round(sem_testar, 1), "ultimo_bom": bons[-1] if bons else None, "conselho": conselho}
