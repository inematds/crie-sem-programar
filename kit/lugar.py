"""lugar: onde construir. Conta os trilhos de cada lugar (4 perguntas de sim ou não) e mostra os que servem à sua ideia.

As respostas de cada lugar estão em dados/lugares.json, à vista, para você discordar e mudar.
"""
import json
from pathlib import Path

from .ciclo import ErroDeUso
from .palavras import simples

DADOS = json.loads((Path(__file__).parent / "dados" / "lugares.json").read_text(encoding="utf-8"))
TRILHOS = {"pecas": "já vem com peças prontas", "sem_instalar": "abre sem instalar nada",
           "avisa_erro": "avisa o erro na hora", "voltar": "volta à versão de antes com facilidade"}


def nota(lugar):
    return sum(bool(lugar["trilhos"][t]) for t in TRILHOS)


def escolher(ideia):
    if not (ideia or "").strip():
        raise ErroDeUso("diga em uma frase o que você quer criar")
    alvo = simples(ideia)
    achados = [(sum(simples(g) in alvo for g in l["gatilhos"]), nota(l), l) for l in DADOS]
    achados = [a for a in achados if a[0]]
    # primeiro o que mais combina com a frase; no empate, o que tem mais trilhos
    achados.sort(key=lambda a: (-a[0], -a[1]))
    return [l for _, _, l in achados]
