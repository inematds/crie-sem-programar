"""conta: quanto do seu limite vai embora quando você multiplica agentes. Só multiplica os SEUS números.

O kit não traz preço de nenhum serviço: preço muda. Você informa quanto uma rodada gasta (o próprio programa de IA mostra).
"""
from .ciclo import ErroDeUso


def calcular(agentes, rodadas, por_rodada, limite=None):
    if agentes < 1 or rodadas < 1:
        raise ErroDeUso("agentes e rodadas começam em 1")
    if por_rodada <= 0 or (limite is not None and limite <= 0):
        raise ErroDeUso("o gasto por rodada e o limite precisam ser maiores que zero")
    total = agentes * rodadas * por_rodada
    r = {"agentes": agentes, "rodadas": rodadas, "por_rodada": por_rodada, "total": total,
         "um_agente": rodadas * por_rodada}
    if limite is not None:
        r["limite"] = limite
        r["porcento"] = round(100 * total / limite, 1)
        r["rodadas_que_cabem"] = int(limite // (agentes * por_rodada))
    return r
