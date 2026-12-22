"""crie-sem-programar: python3 -m kit <grade|lugar|palavras|ciclo|conta>"""
import argparse
import json
import sys

from . import ciclo, conta, grade, lugar, palavras
from .ciclo import ErroDeUso


def num(x):
    return f"{x:,.2f}".rstrip("0").rstrip(".").replace(",", "_").replace(".", ",").replace("_", ".")


def desenho(r):
    a, b = r["trilhos"] >= 3, r["rapidez"] >= 3
    m = lambda t, q: "●" if (a, b) == (t, q) else " "
    cel = lambda t, q, nome: f" {m(t, q)} {nome:<20}"
    risco = "─" * 23
    return "\n".join([
        "                 demora a testar         testa rápido",
        f"               ┌{risco}┬{risco}┐",
        f"  com trilhos  │{cel(True, False, 'ENSAIANDO')}│{cel(True, True, 'CRIANDO')}│",
        f"               ├{risco}┼{risco}┤",
        f"  sem trilhos  │{cel(False, False, 'MONTANDO A FÁBRICA')}│{cel(False, True, 'NO MAR ABERTO')}│",
        f"               └{risco}┴{risco}┘"])


def cmd_grade(a):
    if a.respostas:
        resp = a.respostas.split(",")
    else:
        resp = []
        for i, p in enumerate(grade.perguntas(), 1):
            try:
                resp.append(input(f"{i}. {p} (s/n) "))
            except EOFError:
                raise ErroDeUso(f"faltaram respostas a partir da pergunta {i}")
    r = grade.avaliar(resp)
    if a.json:
        return r
    print(desenho(r))
    print(f"\nTrilhos {r['trilhos']} de 4 · Rapidez {r['rapidez']} de 4\n{r['canto']}: {r['leitura']}\nPróximo passo: {r['proximo']}")


def cmd_lugar(a):
    ls = lugar.escolher(" ".join(a.ideia))
    if a.json:
        return [{**l, "nota": lugar.nota(l)} for l in ls]
    if not ls:
        print("Não reconheci a ideia na minha lista. Diga se é jogo, site, planilha ou app, ou cole na sua IA:\n")
        print(f"Quero criar: {' '.join(a.ideia)}\nQual é o lugar mais simples para fazer a primeira versão, com peças prontas, "
              "sem instalar nada, que avisa o erro e deixa voltar atrás? Dê 2 opções e diga como eu testo cada uma.")
        return None
    for i, l in enumerate(ls, 1):
        print(f"{i}. {l['nome']} · trilhos {lugar.nota(l)} de 4")
        for t, txt in lugar.TRILHOS.items():
            print(f"   {'✓' if l['trilhos'][t] else '✗'} {txt}")
        print(f"   Serve para: {l['serve']}\n   Como testar: {l['teste']}\n   Limite: {l['limite']}")


def cmd_palavras(a):
    frase = " ".join(a.frase)
    ts = palavras.achar(frase, a.area)
    if a.json:
        return {"frase": frase, "termos": ts, "pedido": palavras.pedido(frase, ts)}
    if ts:
        print("O que você disse → como o profissional diz\n")
        for t in ts:
            print(f"• {t['termo']}: {t['explica']}")
        print("\nPedido pronto para colar (mude os números como quiser):\n")
    else:
        print("Não reconheci palavras da minha lista. Cole isto na sua IA para ela ensinar os termos:\n")
    print(palavras.pedido(frase, ts))


def cmd_ciclo(a):
    if a.acao == "comeca":
        d = ciclo.comecar(" ".join(a.texto), a.pasta)
    elif a.acao == "teste":
        if not a.texto:
            raise ErroDeUso('diga o resultado: ciclo teste bom|ruim|quebrou "o que você viu"')
        d = ciclo.testar(a.texto[0], " ".join(a.texto[1:]), a.pasta)
    else:
        d = ciclo.abrir(a.pasta)
    r = ciclo.resumo(d)
    if a.json:
        return r
    print(f"Meta: {r['meta']}\nTestes: {r['testes']}")
    if r["testes"]:
        for i, t in enumerate(d["testes"], 1):
            print(f"  {i}. {t['resultado']}" + (f" · {t['nota']}" if t["nota"] else ""))
        print(f"Tempo médio entre testes: {num(r['media_min'])} min · maior espera: {num(r['maior_min'])} min")
    print(f"Agora: {r['conselho']}")


def cmd_conta(a):
    r = conta.calcular(a.agentes, a.rodadas, a.por_rodada, a.limite)
    if a.json:
        return r
    print(f"1 agente × {r['rodadas']} rodadas = {num(r['um_agente'])}")
    print(f"{r['agentes']} agentes × {r['rodadas']} rodadas = {num(r['total'])} ({r['agentes']} vezes mais)")
    if "limite" in r:
        print(f"Isso é {num(r['porcento'])}% do seu limite de {num(r['limite'])}. "
              f"Com {r['agentes']} agentes cabem {r['rodadas_que_cabem']} rodadas inteiras.")
    print("Mais agentes gastam mais; não deixam um pedido confuso mais claro.")


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description="Crie com IA sem saber programar: quatro movimentos.")
    s = p.add_subparsers(dest="cmd", required=True)
    g = s.add_parser("grade", help="8 perguntas: em que canto você está e o próximo passo")
    g.add_argument("--respostas", help="s,n,s,… (8 respostas)")
    g.set_defaults(f=cmd_grade)
    l = s.add_parser("lugar", help="onde construir a sua ideia")
    l.add_argument("ideia", nargs="+")
    l.set_defaults(f=cmd_lugar)
    w = s.add_parser("palavras", help="troca o pedido vago pelas palavras do ofício")
    w.add_argument("frase", nargs="+")
    w.add_argument("--area", help="jogo, imagem, site ou app")
    w.set_defaults(f=cmd_palavras)
    c = s.add_parser("ciclo", help="relógio do teste: comeca, teste, ver")
    c.add_argument("acao", choices=["comeca", "teste", "ver"])
    c.add_argument("texto", nargs="*")
    c.add_argument("--pasta", default=".")
    c.set_defaults(f=cmd_ciclo)
    k = s.add_parser("conta", help="o que muda no gasto com mais agentes (com os seus números)")
    k.add_argument("--agentes", type=int, required=True)
    k.add_argument("--rodadas", type=int, required=True)
    k.add_argument("--por-rodada", type=float, required=True)
    k.add_argument("--limite", type=float)
    k.set_defaults(f=cmd_conta)
    for x in (g, l, w, c, k):
        x.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        r = a.f(a)
    except ErroDeUso as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    if r is not None:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
