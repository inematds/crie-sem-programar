"""palavras: troca o pedido vago pelas palavras do ofício. Funciona por lista (dados/palavras.json), sem IA.

Entende pedidos em português, inglês e espanhol; a explicação sai em português. Só sugere o que reconheceu e diz
quando não reconheceu nada: nesse caso, entrega o pedido pronto para a IA ensinar os dez termos daquele ofício.
"""
import json
import re
import unicodedata
from pathlib import Path

from .ciclo import ErroDeUso

DADOS = json.loads((Path(__file__).parent / "dados" / "palavras.json").read_text(encoding="utf-8"))


def simples(texto):
    s = unicodedata.normalize("NFD", texto.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return " " + re.sub(r"[^a-z0-9]+", " ", s).strip() + " "


def achar(frase, area=None):
    if not (frase or "").strip():
        raise ErroDeUso("escreva o que você quer, do seu jeito")
    if area and area not in {t["area"] for t in DADOS}:
        raise ErroDeUso("área desconhecida; use: " + ", ".join(sorted({t["area"] for t in DADOS})))
    alvo = simples(frase)
    return [t for t in DADOS if (not area or t["area"] == area) and any(simples(g) in alvo for g in t["gatilhos"])]


def pedido(frase, termos):
    if not termos:
        return aula(frase)
    linhas = [f"Quero: {frase.strip()}", "Em termos do ofício:"]
    linhas += [f"- {t['termo']}: {t['pedir']}" for t in termos]
    linhas.append("Faça só isso nesta rodada e me diga como eu testo em menos de um minuto.")
    return "\n".join(linhas)


def aula(oficio):
    return (f"Quero criar: {oficio.strip()}\nAntes de fazer qualquer coisa, me ensine os 10 termos que um profissional "
            "dessa área usaria para pedir isso. Para cada um: o nome, o que muda no resultado e um exemplo de pedido com "
            "número (tamanho, tempo ou quantidade). Depois pergunte quais eu quero e espere a minha resposta.")
