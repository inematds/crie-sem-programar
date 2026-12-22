# Playbook: from an empty folder to the first version that opens

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. What you'll build

A small browser game that AI builds from your request, with a record of each test. At the end, swap the game for your own idea and repeat the process.

```text
idea ──▶ place ──▶ words ──▶ AI builds ──▶ you test ──┬─ bom ──────▶ save a copy ──────────┐
                               ▲                     ├─ ruim ─────▶ ask for 1 fix ────────┤
                               │                     └─ quebrou 2x ▶ go back to last good version
                               └───────────────────────────────────────────────────────┘
```

## 2. Before you start

| What you need | How to check | Cost (December 22, 2026) |
|---|---|---|
| Python 3.10 or later | `python3 --version` | free |
| Git (keeps track of project versions) | `git --version` | free |
| Claude Code, already signed in | `claude --version` | the plan you already have |
| A browser and a keyboard | — | — |

Tested on Linux. If you use Codex, use the alternate command in step 5. The kit's output is in Portuguese.

## 3. The final folder structure

```text
crie/
├── crie-sem-programar/     the Create without coding kit, downloaded from GitHub
└── meu-jogo/
    ├── pedido.txt          what you ask the AI to build
    ├── jogo.html           the current version
    ├── jogo-bom.html       the last good version
    └── .ciclo.json         the test log (created by the kit)
```

## 4. Steps

### Step 1: download the kit · 🧠 you

```bash
mkdir crie && cd crie
git clone https://github.com/inematds/crie-sem-programar
mkdir meu-jogo
cd crie-sem-programar
python3 -m unittest discover -s tests
```

**Check** that the last line is `OK`, after `Ran 31 tests`. Stay in this folder. Run all the commands below from here.

### Step 2: find your corner · 🧠 you

```bash
python3 -m kit grade
```

Answer the 8 questions with `s` (yes) or `n` (no). **Check** that you see a chart with a `●` marker and a line that reads `Próximo passo` (Next step).

### Step 3: choose where to build · ⚙️ script

```bash
python3 -m kit lugar "um jogo simples de navegador"
```

**Check** that `Uma página só (arquivo HTML)` (A single page (HTML file)) is first on the list. That's where you'll build the game.

### Step 4: put your request together · ⚙️ script + 🧠 you

```bash
python3 -m kit palavras "a esquiva precisa ficar boa" --area jogo
```

**Check** that you see `dodge roll com i-frames` (dodge roll with i-frames) and a ready-to-use prompt. Now save the full prompt, which combines that term with the rest of the game description.

```bash
cat > ../meu-jogo/pedido.txt <<'FIM'
Create a side-view 2D game in a single HTML file (960x540 canvas, no external libraries, no sound).
A blue character stands in an arena. Red blocks come in from the right along the ground. Use the arrow keys to move and the SPACE key to dodge.
The dodge is a 170 px roll over 320 ms with a full rotation, invincibility from 40 to 280 ms, and 120 ms of recovery.
Show a scoreboard in English that counts blocks dodged and collisions.
Return ONLY the complete HTML, with no explanation or code fences.
FIM
python3 -m kit ciclo comeca "o boneco rola e desvia do bloco" --pasta ../meu-jogo
```

**Check** for `Meta: o boneco rola e desvia do bloco` (Goal: the character rolls and dodges the block) and `Testes: 0` (Tests: 0).

### Step 5: the AI builds the game · 🤖 Claude Code

```bash
claude -p --tools "" < ../meu-jogo/pedido.txt > ../meu-jogo/jogo.html
head -c 15 ../meu-jogo/jogo.html
```

This takes one to three minutes. **Check** that you see `<!DOCTYPE html>`. If you see something else, go to section 6.

With Codex, run the following command.

We have not tested this command; we did test the Claude Code one.

```bash
codex exec --skip-git-repo-check -s read-only -o ../meu-jogo/jogo.html - < ../meu-jogo/pedido.txt
```

### Step 6: play-test the game · 🧠 you

Double-click `meu-jogo/jogo.html` to open it. Move with the arrow keys and press Space when the block reaches you. Then record what happened as `bom` (good), `ruim` (bad), or `quebrou` (broken).

```bash
python3 -m kit ciclo teste bom "rolou e passou pelo bloco" --pasta ../meu-jogo
cp ../meu-jogo/jogo.html ../meu-jogo/jogo-bom.html
```

**Check** that you see `1. bom · rolou e passou pelo bloco` (1. good · rolled past the block) and a line beginning with `Agora:` (Now:) with advice on what to do next. Save a copy only when the test result is `bom`.

### Step 7: make one change at a time · 🤖 + 🧠

Describe just the change and send it to the AI along with the current game.

```bash
{ echo "Change only this in the game below: the blocks get 5% faster every 20 seconds, up to double the speed. Return ONLY the complete HTML, with no code fences."; cat ../meu-jogo/jogo.html; } > ../meu-jogo/mudanca.txt
claude -p --tools "" < ../meu-jogo/mudanca.txt > ../meu-jogo/novo.html
mv ../meu-jogo/novo.html ../meu-jogo/jogo.html
```

Test the game and log the result as in step 6. **Check** that the test count goes up and you can see the average time between tests.

### Step 8: broke twice? Roll back · 🧠 you

```bash
cp ../meu-jogo/jogo-bom.html ../meu-jogo/jogo.html
python3 -m kit ciclo ver --pasta ../meu-jogo
```

**Check** that the game opens again as it did in the last good version.

## 5. Scheduling and monitoring

Nothing is scheduled. You start each round yourself. The log is stored in `meu-jogo/.ciclo.json`. Use a different folder for each new idea.

## 6. Troubleshooting

| What you see | How to fix it |
|---|---|
| The file starts with three backticks or a sentence | Repeat step 5. If it happens again, delete everything in the file before `<!DOCTYPE` and after `</html>`. |
| The browser shows a blank screen | Record `quebrou`, ask "the screen went blank, fix only that," and send the file along as in step 7. |
| The movement feels different from what you wanted | Look for a more precise term. Run `palavras` again or describe what you see in a short clip of the movement. |
| `erro: já existe um ciclo nesta pasta` (error: a cycle already exists in this folder) | You've already started a cycle there. Use `ciclo ver` or create a different folder. |
| `erro: o resultado é bom, ruim ou quebrou` (error: the result must be good, bad, or broken) | The first word after `teste` must be one of those three options. |

## 7. Next steps

- Swap the game for your own idea and repeat steps 3 and 4.
- Add a missing term from your field to `kit/dados/palavras.json`, then run the tests.
- Will your project handle money, passwords, or customer data? Ask someone with relevant expertise to review it before making it public.
