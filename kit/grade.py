"""grade: onde você está. Duas réguas (trilhos do lugar × rapidez do teste), quatro cantos, um próximo passo.

É um esquema didático do INEMA para decidir o que mudar primeiro. Não é medição nem teste científico.
"""
from .ciclo import ErroDeUso

PERGUNTAS = [
    ("trilhos", "O lugar onde você cria já vem com peças prontas (blocos, modelos, componentes)?"),
    ("trilhos", "Dá para ver o resultado sem instalar nem configurar nada além do próprio lugar?"),
    ("trilhos", "O lugar avisa o erro na hora, em vez de só quebrar depois?"),
    ("trilhos", "Dá para voltar à versão de antes com um ou dois cliques?"),
    ("rapidez", "Você abriu e usou o resultado de verdade nos últimos 10 minutos de trabalho?"),
    ("rapidez", "Você já tem alguma coisa que funciona, mesmo pequena e feia?"),
    ("rapidez", "Você pede uma mudança por vez e testa antes de pedir a próxima?"),
    ("rapidez", "Você joga fora a versão que quebrou duas vezes, em vez de insistir nela?"),
]

CANTOS = {
    (True, True): ("CRIANDO", "Lugar com trilhos e teste rápido.",
                   "Continue assim. Melhore as palavras do pedido: `palavras \"o que você quer\"`."),
    (True, False): ("ENSAIANDO", "O lugar ajuda, mas você demora a testar.",
                    "Peça a menor versão que dá para abrir e teste hoje: `ciclo comeca \"…\"`."),
    (False, True): ("NO MAR ABERTO", "Você testa rápido, mas o lugar não segura os erros.",
                    "Leve a mesma ideia para um lugar com trilhos: `lugar \"o que quero criar\"`."),
    (False, False): ("MONTANDO A FÁBRICA", "Muita ferramenta e nada para usar ainda.",
                     "Pare de configurar. Escolha um lugar com trilhos (`lugar`) e teste a primeira versão hoje."),
}


def perguntas():
    return [p for _, p in PERGUNTAS]


def avaliar(respostas):
    if len(respostas) != len(PERGUNTAS):
        raise ErroDeUso(f"são {len(PERGUNTAS)} respostas (s ou n); vieram {len(respostas)}")
    limpas = []
    for r in respostas:
        r = r.strip().lower()
        if r in ("s", "sim", "y", "yes", "si", "sí"):
            limpas.append(True)
        elif r in ("n", "não", "nao", "no"):
            limpas.append(False)
        else:
            raise ErroDeUso(f"resposta não entendida: {r!r} (use s ou n)")
    pontos = {"trilhos": 0, "rapidez": 0}
    for (eixo, _), r in zip(PERGUNTAS, limpas):
        pontos[eixo] += r
    canto = CANTOS[(pontos["trilhos"] >= 3, pontos["rapidez"] >= 3)]
    return {**pontos, "canto": canto[0], "leitura": canto[1], "proximo": canto[2]}
