# 🎮 Crie sem programar

[![Crie sem programar: quatro movimentos para você também criar com IA](guia/assets/banner.jpg)](https://inematds.github.io/crie-sem-programar/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Um kit gratuito para quem tem uma ideia de jogo, página ou aplicativo e nunca programou. Em dezembro de 2026, um streamer que não sabia o que é Git criou jogos com IA ao vivo, e engenheiros de empresas de IA entraram para ajudar. O kit traz os quatro movimentos que deram certo: mostrar o que você quer, escolher um lugar com trilhos, usar as palavras do ofício e testar a cada poucos minutos. Para usar, você precisa de um computador e de uma IA que mexe em arquivos, como o Claude Code ou o Codex.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/crie-sem-programar/guia/**

## Três visões

| Visão | Onde | Para quê |
|---|---|---|
| **Roadmap (trilha)** | [o guia](https://inematds.github.io/crie-sem-programar/guia/) | entender os 4 movimentos e o que foi fato na live |
| **Playbook** | [PLAYBOOK.md](PLAYBOOK.md) | da pasta vazia à primeira versão que abre |
| **Kit** | este repositório | rodar: `python3 -m kit <comando>` |

## Para começar: cole este pedido na sua IA

Abra o Claude Code ou o Codex numa pasta vazia e cole:

```text
Leia o repositório https://github.com/inematds/crie-sem-programar (o README e a pasta kit). Eu não sei programar e quero criar algo com você. Fale em linguagem simples e não instale nem mude nada antes do meu sim. Com o meu sim, baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois siga nesta ordem: 1) faça comigo as 8 perguntas da grade, uma por vez, e me diga em que canto estou; 2) pergunte a minha ideia em uma frase e use o comando lugar para me mostrar onde construir, com os limites; 3) pergunte como eu quero que fique, aceite print ou vídeo curto, e use o comando palavras para montar o pedido com os termos do ofício, explicando cada um; 4) comece um ciclo e construa só a menor versão que eu consiga abrir, dizendo como eu testo em menos de um minuto; 5) espere eu responder bom, ruim ou quebrou, anote no ciclo e siga o conselho dele. Faça uma mudança por vez. Use um agente só. Se quebrar duas vezes seguidas, volte à última versão boa.
```

- **Quer só ver, sem instalar?** Jogue no navegador o mesmo jogo feito com dois pedidos: [o vago](https://inematds.github.io/crie-sem-programar/exemplos/esquiva/vago.html) e [o com as palavras](https://inematds.github.io/crie-sem-programar/exemplos/esquiva/com-palavras.html).
- **Onde baixar?** Não há instalador: o kit é uma pasta de arquivos. Repositório: **https://github.com/inematds/crie-sem-programar**

## Baseado em (consultado em 22/12/2026)

| Fonte | O que diz |
|---|---|
| [Net Influencer](https://www.netinfluencer.com/xqc-vibe-coding-live-show-ai-companies-join-stream/) | pico de 81.540 pessoas na live de 13/12, mais que o triplo dos picos do começo do mês |
| [TechOrCoffee](https://techorcoffee.com/blog/xqc-built-games-with-ai-agents-live-no-code-needed) | o rolamento filmado pela webcam virou movimento do personagem; medidor em US$ 8.215,37 ("leitura de medidor, não conta confirmada") |
| [Post de Lauren Tan, 11/12](https://x.com/poteto/status/2131297203998036158) | "generational prompter"; ela e Thariq, da OpenAI, entraram na live em 13/12 |
| [Post do líder do Codex, 14/12](https://x.com/thsottiaux/status/2132327938427425201) | ajuste que libera **até** 128 agentes; é teto, não uso medido |
| [Teachsy, situação em 16/12](https://teachsy.io/insights/xqc-vibe-coding/) | os jogos não tinham link público nem data |
| [MindStudio](https://www.mindstudio.ai/blog/xqc-ai-vibe-coding-streamer) | ele nunca tinha ouvido falar de Git quando o assunto apareceu no chat (fonte secundária) |
| [Gizmodo, 14/12](https://gizmodo.com/streamer-xqc-is-rage-prompting-a-video-game-with-openais-help-he-should-probably-relax-2000852426) | a crítica ao jeito de gritar com a IA |

A grade dos 4 cantos e a contagem de trilhos são esquemas do INEMA para ensinar. O kit não é do streamer nem das empresas citadas.

## Quanto custa

O guia e o kit são gratuitos, e o kit não cobra por uso. Para criar, você precisa de um computador e de uma IA que mexe em arquivos, como o Claude Code ou o Codex, no plano que você já tem. Cada pedido gasta o limite desse plano. O preço do plano, confira no site oficial.

- **🧠 IA:** O Claude Code ou o Codex cria a primeira versão e faz cada mudança. Cada pedido gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** As 8 perguntas, a escolha do lugar, as palavras do ofício, o relógio do teste e a conta dos agentes rodam no seu computador, sem gastar IA.

## O que vem no kit

Este kit serve para levar a sua ideia de jogo, página ou aplicativo à primeira versão que abre e funciona, com a ajuda de uma IA, mesmo sem saber programar. Para isso, você recebe:

**As peças principais**

- **[Grade dos 4 cantos](kit/grade.py)**: faz 8 perguntas de sim ou não, mostra em que canto você está e diz o próximo passo.
- **[Escolha do lugar](kit/lugar.py)**: procura, entre 6 lugares, os que combinam com a sua ideia e mostra as facilidades, como testar e o limite de cada um.
- **[Palavras do ofício](kit/palavras.py)**: acha na sua frase os termos que um profissional usaria, explica cada um e monta o pedido para colar na IA.
- **[Relógio do teste](kit/ciclo.py)**: anota cada teste como bom, ruim ou quebrou, mostra o tempo entre eles e aconselha o que fazer agora.
- **[Conta dos agentes](kit/conta.py)**: multiplica os seus números e mostra quanto gastam vários agentes, que são IAs trabalhando ao mesmo tempo.

**O que vem junto**

- **[Listas que você pode mudar](kit/dados)**: guardam os 6 lugares e os 17 termos em arquivos de texto, para você ler, discordar e acrescentar os seus.
- **[Playbook passo a passo](PLAYBOOK.md)**: leva você da pasta vazia a um jogo pequeno no navegador, com o que conferir em cada passo e o que fazer se der errado.
- **[Exemplo da esquiva](exemplos/esquiva)**: traz dois pedidos, um vago e um com as palavras certas, e o jogo que a IA entregou para cada um, para você comparar.
- **[Testes do kit](tests/test_kit.py)**: conferem, com 31 verificações automáticas, se as peças do kit respondem como deveriam no seu computador.

---

## O processo, do início ao fim

Quem faz: 🧠 sessão (você, com ou sem a IA ao lado) · ⚙️ script · 🤖 `claude -p` (ou Codex).

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/crie-sem-programar && cd crie-sem-programar` | 🧠 |
| 2 | Conferir que está tudo certo | `python3 -m unittest discover -s tests` → `Ran 31 tests … OK` | ⚙️ |
| 3 | Descobrir o seu canto | `python3 -m kit grade` | 🧠 |
| 4 | Escolher o lugar | `python3 -m kit lugar "controle de estoque da loja"` | ⚙️ |
| 5 | Montar o pedido | `python3 -m kit palavras "quero uma página bonita pra minha loja"` | ⚙️ |
| 6 | Começar o relógio | `python3 -m kit ciclo comeca "o boneco rola e desvia do bloco"` | 🧠 |
| 7 | Construir a menor versão | cole o pedido no Claude Code ou no Codex | 🤖 |
| 8 | Testar e anotar | `python3 -m kit ciclo teste bom "rolou"` · `ruim` · `quebrou` | 🧠 |
| 9 | Seguir o conselho e voltar ao 7 | `python3 -m kit ciclo ver` | ⚙️ |

## Instalação técnica

**Pré-requisitos:** Python 3.10+ (testado com 3.12 em Linux, 22/12/2026). Só biblioteca padrão; o kit não usa internet, conta, API nem modelo.

### Comandos

| Comando | O que faz |
|---|---|
| `python3 -m kit grade [--respostas s,n,…]` | 8 perguntas → um dos 4 cantos e o próximo passo |
| `python3 -m kit lugar "<ideia>"` | lugares que servem, trilhos de cada um, como testar e o limite |
| `python3 -m kit palavras "<frase>" [--area jogo\|imagem\|site\|app]` | termos do ofício e o pedido pronto; entende frases em PT, EN e ES |
| `python3 -m kit ciclo comeca\|teste\|ver [--pasta P]` | relógio do teste; grava `.ciclo.json` na pasta |
| `python3 -m kit conta --agentes N --rodadas N --por-rodada X [--limite Y]` | multiplica os **seus** números; o kit não traz preço de serviço |

Todos aceitam `--json`. Erro de uso sai com código 2.

Exemplo real:

```text
$ python3 -m kit conta --agentes 128 --rodadas 10 --por-rodada 0.5 --limite 200
1 agente × 10 rodadas = 5
128 agentes × 10 rodadas = 640 (128 vezes mais)
Isso é 320% do seu limite de 200. Com 128 agentes cabem 3 rodadas inteiras.
Mais agentes gastam mais; não deixam um pedido confuso mais claro.
```

### Arquivos

| Caminho | Para quê |
|---|---|
| `kit/grade.py` | as 8 perguntas e os 4 cantos |
| `kit/lugar.py` · `kit/dados/lugares.json` | 6 lugares e os trilhos de cada um |
| `kit/palavras.py` · `kit/dados/palavras.json` | 17 termos, com gatilhos em 3 línguas |
| `kit/ciclo.py` | o relógio do teste |
| `kit/conta.py` | a conta dos agentes |
| `exemplos/esquiva/` | os dois pedidos e os dois jogos, como a IA entregou |
| `tests/test_kit.py` | 31 testes |

### Como foi feito o teste da esquiva

Os dois pedidos têm o mesmo começo e mudam só a frase da esquiva (`exemplos/esquiva/pedido-*.txt`). Cada um rodou **uma vez**, em 22/12/2026, com `claude -p --model claude-sonnet-5-5 --tools ""`, e o HTML foi guardado sem retoque. O vago virou um pulo; o com as palavras virou o rolamento. É um exemplo, não uma estatística: outra rodada pode sair diferente.

### Limites

- Os trilhos de cada lugar são julgamento nosso, à vista em `lugares.json`. Discorde e mude.
- `palavras` procura termos numa lista; não entende a frase. Quando não reconhece, diz e entrega um pedido para a IA ensinar.
- As respostas do kit saem em português.

## Guias relacionados

- [prompts10x](https://inematds.github.io/prompts10x/guia/) (peça mais à IA, com régua) · [Revisão cruzada](https://inematds.github.io/revisao-cruzada/guia/) (uma IA confere a outra)

---

Grátis no [inema.club](https://inema.club), direto na internet. Licença MIT.
