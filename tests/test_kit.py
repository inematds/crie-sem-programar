import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from kit import ciclo, conta, grade, lugar, palavras
from kit.__main__ import main
from kit.ciclo import ErroDeUso

RAIZ = Path(__file__).resolve().parent.parent


def rodar(*args):
    o, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
        cod = main(list(args))
    return cod, o.getvalue(), e.getvalue()


class Grade(unittest.TestCase):
    def test_quatro_cantos(self):
        casos = {"s,s,s,s,s,s,s,s": "CRIANDO", "s,s,s,n,n,n,n,n": "ENSAIANDO",
                 "n,n,n,s,s,s,s,n": "NO MAR ABERTO", "n,n,n,n,n,n,n,n": "MONTANDO A FÁBRICA"}
        for r, canto in casos.items():
            self.assertEqual(grade.avaliar(r.split(","))["canto"], canto)

    def test_dois_de_quatro_nao_basta(self):
        self.assertEqual(grade.avaliar("s,s,n,n,s,s,n,n".split(","))["canto"], "MONTANDO A FÁBRICA")

    def test_aceita_ingles_e_espanhol(self):
        self.assertEqual(grade.avaliar("yes,sí,si,y,sim,S,no,não".split(","))["trilhos"], 4)

    def test_resposta_invalida_ou_faltando(self):
        with self.assertRaises(ErroDeUso):
            grade.avaliar(["s"] * 7)
        with self.assertRaises(ErroDeUso):
            grade.avaliar(["talvez"] * 8)

    def test_um_ponto_so_no_desenho(self):
        cod, o, _ = rodar("grade", "--respostas", "n,n,n,n,n,n,n,n")
        self.assertEqual((cod, o.count("●")), (0, 1))


class Lugar(unittest.TestCase):
    def nomes(self, ideia):
        return [l["nome"] for l in lugar.escolher(ideia)]

    def test_escolhas(self):
        self.assertEqual(self.nomes("controle de estoque da loja")[0], "Planilha com script (Google Planilhas)")
        self.assertEqual(self.nomes("um jogo 3D para jogar com amigos")[0], "Roblox Studio")
        self.assertEqual(self.nomes("uma landing para a padaria")[0], "Uma página só (arquivo HTML)")

    def test_tres_linguas(self):
        for frase in ("quero um jogo", "I want a game", "quiero un juego"):
            self.assertIn("Uma página só (arquivo HTML)", self.nomes(frase))

    def test_nao_reconhece_e_diz(self):
        self.assertEqual(self.nomes("xpto"), [])
        self.assertIn("Não reconheci", rodar("lugar", "xpto")[1])

    def test_unreal_tem_menos_trilhos_que_roblox(self):
        n = {l["nome"]: lugar.nota(l) for l in lugar.DADOS}
        self.assertLess(n["Unreal Engine 5"], n["Roblox Studio"])

    def test_dados_completos(self):
        for l in lugar.DADOS:
            self.assertEqual(set(l["trilhos"]), set(lugar.TRILHOS))
            self.assertTrue(l["teste"] and l["limite"] and l["gatilhos"])


class Palavras(unittest.TestCase):
    def termos(self, f, area=None):
        return [t["termo"] for t in palavras.achar(f, area)]

    def test_portugues(self):
        self.assertIn("iluminação global", self.termos("quero que pareça com a vida real"))
        self.assertIn("dodge roll com i-frames", self.termos("a esquiva está ruim"))

    def test_ingles(self):
        self.assertIn("iluminação global", self.termos("make it look like real life"))
        self.assertIn("ease-out", self.termos("the movement feels stiff"))

    def test_espanhol(self):
        self.assertIn("tempo de carregamento", self.termos("la página tarda mucho"))
        self.assertIn("core loop", self.termos("el juego es aburrido"))

    def test_dono_de_loja(self):
        self.assertIn("hierarquia visual", self.termos("quero uma página bonita pra minha loja"))
        self.assertIn("hierarquia visual", self.termos("quero um site bonito para minha loja", "site"))
        self.assertEqual(lugar.escolher("um formulário de pedidos")[0]["nome"], "Planilha com script (Google Planilhas)")

    def test_palavra_inteira(self):
        # "cor" não pode casar dentro de "corrida"
        self.assertNotIn("paleta e contraste", self.termos("um jogo de corrida"))

    def test_sem_termo_vira_aula(self):
        self.assertEqual(self.termos("xpto"), [])
        self.assertIn("10 termos", palavras.pedido("xpto", []))

    def test_area(self):
        self.assertEqual(self.termos("esquiva realista", "imagem"), ["iluminação global"])
        with self.assertRaises(ErroDeUso):
            palavras.achar("x", "cozinha")

    def test_pedido_leva_numero_e_teste(self):
        p = palavras.pedido("esquiva melhor", palavras.achar("esquiva melhor"))
        self.assertIn("320 ms", p)
        self.assertIn("como eu testo", p)


class Ciclo(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.p = self.t.name

    def test_media_e_maior(self):
        ciclo.comecar("pular", self.p, agora=0)
        ciclo.testar("bom", "", self.p, agora=240)
        d = ciclo.testar("ruim", "", self.p, agora=840)
        r = ciclo.resumo(d, agora=840)
        self.assertEqual((r["media_min"], r["maior_min"], r["ultimo_bom"]), (7.0, 10.0, 1))

    def test_avisa_sem_testar(self):
        d = ciclo.comecar("pular", self.p, agora=0)
        self.assertIn("sem testar", ciclo.resumo(d, agora=11 * 60)["conselho"])
        self.assertNotIn("sem testar", ciclo.resumo(d, agora=9 * 60)["conselho"])

    def test_quebrou_duas_volta_ao_bom(self):
        ciclo.comecar("pular", self.p, agora=0)
        for i, res in enumerate(["bom", "quebrou", "quebrou"], 1):
            d = ciclo.testar(res, "", self.p, agora=i * 60)
        self.assertIn("volte ao teste 1", ciclo.resumo(d, agora=200)["conselho"])

    def test_quebrou_uma_nao_joga_fora(self):
        ciclo.comecar("pular", self.p, agora=0)
        d = ciclo.testar("quebrou", "", self.p, agora=60)
        self.assertNotIn("Jogue", ciclo.resumo(d, agora=61)["conselho"])

    def test_quebrou_duas_sem_bom(self):
        ciclo.comecar("pular", self.p, agora=0)
        ciclo.testar("quebrou", "", self.p, agora=60)
        d = ciclo.testar("quebrou", "", self.p, agora=120)
        self.assertIn("pedido menor", ciclo.resumo(d, agora=121)["conselho"])

    def test_nao_apaga_ciclo_existente(self):
        ciclo.comecar("um", self.p, agora=0)
        with self.assertRaises(ErroDeUso):
            ciclo.comecar("dois", self.p, agora=1)
        self.assertEqual(ciclo.abrir(self.p)["meta"], "um")

    def test_erros(self):
        with self.assertRaises(ErroDeUso):
            ciclo.abrir(self.p)
        ciclo.comecar("um", self.p, agora=0)
        with self.assertRaises(ErroDeUso):
            ciclo.testar("ótimo", "", self.p)


class Conta(unittest.TestCase):
    def test_multiplica(self):
        r = conta.calcular(128, 10, 0.5, limite=200)
        self.assertEqual((r["um_agente"], r["total"], r["porcento"], r["rodadas_que_cabem"]), (5, 640, 320, 3))

    def test_recusa(self):
        for a in ((0, 1, 1), (1, 0, 1), (1, 1, 0)):
            with self.assertRaises(ErroDeUso):
                conta.calcular(*a)


class Linha(unittest.TestCase):
    def test_json_valido(self):
        for args in (("grade", "--respostas", "s,s,s,s,s,s,s,s"), ("lugar", "jogo"), ("palavras", "esquiva"),
                     ("conta", "--agentes", "2", "--rodadas", "3", "--por-rodada", "1")):
            cod, o, _ = rodar(*args, "--json")
            self.assertEqual(cod, 0)
            json.loads(o)

    def test_erro_sai_com_2(self):
        cod, _, e = rodar("conta", "--agentes", "0", "--rodadas", "1", "--por-rodada", "1")
        self.assertEqual(cod, 2)
        self.assertIn("erro:", e)

    def test_ciclo_pela_linha(self):
        with tempfile.TemporaryDirectory() as p:
            self.assertEqual(rodar("ciclo", "comeca", "pular", "--pasta", p)[0], 0)
            self.assertIn("1. bom · pulou", rodar("ciclo", "teste", "bom", "pulou", "--pasta", p)[1])

    def test_exemplo_da_esquiva_esta_completo(self):
        for n in ("pedido-vago.txt", "pedido-com-palavras.txt", "vago.html", "com-palavras.html"):
            self.assertGreater((RAIZ / "exemplos" / "esquiva" / n).stat().st_size, 200, n)


if __name__ == "__main__":
    unittest.main()
