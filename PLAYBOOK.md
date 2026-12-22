# Playbook: da pasta vazia à primeira versão que abre

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. O que você vai construir

Um jogo pequeno que abre no navegador, feito por uma IA a partir do seu pedido, com um registro de cada teste. No fim você troca o jogo pela sua ideia e repete.

```text
ideia ──▶ lugar ──▶ palavras ──▶ IA constrói ──▶ você testa ──┬─ bom ──────▶ guarda uma cópia ─┐
                                     ▲                        ├─ ruim ─────▶ pede 1 conserto ──┤
                                     │                        └─ quebrou 2x ▶ volta ao último bom
                                     └────────────────────────────────────────────────────────┘
```

## 2. Antes de começar

| Precisa | Conferir | Custo (22/12/2026) |
|---|---|---|
| Python 3.10 ou mais novo | `python3 --version` | grátis |
| Git (guarda as versões do projeto) | `git --version` | grátis |
| Claude Code, já com login feito | `claude --version` | o plano que você já tem |
| Um navegador e um teclado | — | — |

Testado em Linux. Usa o Codex? No passo 5, troque o comando pelo bloco indicado lá.

## 3. A árvore no final

```text
crie/
├── crie-sem-programar/     o kit, baixado do GitHub
└── meu-jogo/
    ├── pedido.txt          o que você pede para a IA
    ├── jogo.html           a versão atual
    ├── jogo-bom.html       a última versão boa
    └── .ciclo.json         o registro dos testes (o kit cria)
```

## 4. Passos

### Passo 1: baixar o kit · 🧠 você

```bash
mkdir crie && cd crie
git clone https://github.com/inematds/crie-sem-programar
mkdir meu-jogo
cd crie-sem-programar
python3 -m unittest discover -s tests
```

**Conferir:** a última linha é `OK`, depois de `Ran 31 tests`. Fique nesta pasta: todos os comandos abaixo rodam daqui.

### Passo 2: descobrir o seu canto · 🧠 você

```bash
python3 -m kit grade
```

Responda `s` ou `n` às 8 perguntas. **Conferir:** aparece um quadro com um ponto `●` e a linha `Próximo passo`.

### Passo 3: escolher o lugar · ⚙️ script

```bash
python3 -m kit lugar "um jogo simples de navegador"
```

**Conferir:** o primeiro da lista é `Uma página só (arquivo HTML)`. É onde vamos construir.

### Passo 4: montar o pedido · ⚙️ script + 🧠 você

```bash
python3 -m kit palavras "a esquiva precisa ficar boa" --area jogo
```

**Conferir:** aparece `dodge roll com i-frames` e um pedido pronto. Agora grave o pedido completo, que junta esse termo ao resto do jogo:

```bash
cat > ../meu-jogo/pedido.txt <<'FIM'
Crie um jogo 2D visto de lado em um único arquivo HTML (canvas 960x540, sem biblioteca externa, sem som).
Um boneco azul fica numa arena; blocos vermelhos vêm da direita pelo chão; as setas andam e a tecla ESPAÇO esquiva.
A esquiva é um rolamento (dodge roll) de 170 px em 320 ms com giro completo, invencível entre 40 e 280 ms e 120 ms de recuperação.
Mostre um placar de blocos esquivados e de batidas, em português.
Responda SOMENTE com o HTML completo, sem explicação e sem cercas de código.
FIM
python3 -m kit ciclo comeca "o boneco rola e desvia do bloco" --pasta ../meu-jogo
```

**Conferir:** `Meta: o boneco rola e desvia do bloco` e `Testes: 0`.

### Passo 5: a IA constrói · 🤖 Claude Code

```bash
claude -p --tools "" < ../meu-jogo/pedido.txt > ../meu-jogo/jogo.html
head -c 15 ../meu-jogo/jogo.html
```

Demora de um a três minutos. **Conferir:** aparece `<!DOCTYPE html>`. Se aparecer outra coisa, veja a seção 6.

Com o Codex:

Não testamos este comando; o do Claude Code, sim.

```bash
codex exec --skip-git-repo-check -s read-only -o ../meu-jogo/jogo.html - < ../meu-jogo/pedido.txt
```

### Passo 6: testar de verdade · 🧠 você

Abra `meu-jogo/jogo.html` com dois cliques. Ande com as setas e aperte espaço quando o bloco chegar. Depois anote o que viu (`bom`, `ruim` ou `quebrou`):

```bash
python3 -m kit ciclo teste bom "rolou e passou pelo bloco" --pasta ../meu-jogo
cp ../meu-jogo/jogo.html ../meu-jogo/jogo-bom.html
```

**Conferir:** `1. bom · rolou e passou pelo bloco` e a linha `Agora:` com o conselho. Só faça a cópia quando o teste for `bom`.

### Passo 7: uma mudança por vez · 🤖 + 🧠

Escreva só a mudança e mande junto o jogo atual:

```bash
{ echo "Mude só isto no jogo abaixo: os blocos ficam 5% mais rápidos a cada 20 segundos, até o dobro da velocidade. Responda SOMENTE com o HTML completo, sem cercas de código."; cat ../meu-jogo/jogo.html; } > ../meu-jogo/mudanca.txt
claude -p --tools "" < ../meu-jogo/mudanca.txt > ../meu-jogo/novo.html
mv ../meu-jogo/novo.html ../meu-jogo/jogo.html
```

Teste e anote como no passo 6. **Conferir:** o número de testes sobe e aparece o tempo médio entre eles.

### Passo 8: quebrou duas vezes? Volte · 🧠 você

```bash
cp ../meu-jogo/jogo-bom.html ../meu-jogo/jogo.html
python3 -m kit ciclo ver --pasta ../meu-jogo
```

**Conferir:** o jogo volta a abrir como na última versão boa.

## 5. Agendamento e monitoramento

Não há nada agendado: você está no comando de cada rodada. O registro fica em `meu-jogo/.ciclo.json`. Para começar outra ideia, use outra pasta.

## 6. Quando der errado

| O que aparece | Correção |
|---|---|
| O arquivo começa com três crases ou com uma frase | peça de novo o passo 5; se repetir, apague no arquivo tudo antes de `<!DOCTYPE` e depois de `</html>` |
| Tela branca no navegador | anote `quebrou`, peça "a tela ficou branca, conserte só isso" e mande o arquivo junto, como no passo 7 |
| O movimento saiu diferente do que você queria | falta palavra: rode `palavras` de novo ou descreva um vídeo curto do movimento |
| `erro: já existe um ciclo nesta pasta` | você já começou ali: use `ciclo ver` ou crie outra pasta |
| `erro: o resultado é bom, ruim ou quebrou` | a primeira palavra depois de `teste` tem de ser uma dessas três |

## 7. Próximos passos

- Troque o jogo pela sua ideia: refaça os passos 3 e 4 com ela.
- O termo que falta no seu ofício entra em `kit/dados/palavras.json`; rode os testes depois.
- Vai lidar com dinheiro, senha ou dados de clientes? Peça a revisão de alguém da área antes de abrir ao público.
