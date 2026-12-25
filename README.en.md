# 🎮 Create without coding

[![Create without coding: four moves to help you create with AI](guia/assets/banner-en.jpg)](https://inematds.github.io/crie-sem-programar/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free kit for anyone who has an idea for a game, a web page, or an app and has never written code. In December 2026, a streamer who didn't know what Git was built games with AI live, and engineers from AI companies joined to help. The kit lays out the four moves that worked. Show what you want, choose a place with guardrails, use the terms of the trade, and test every few minutes. To use it, you need a computer and an AI tool that can work with files, such as Claude Code or Codex.

## 📖 User guide

The full guide, including the landing page and step-by-step instructions, is at **https://inematds.github.io/crie-sem-programar/guia/en/**

## Three views

| View | Where | What it's for |
|---|---|---|
| **Roadmap (learning path)** | [the guide](https://inematds.github.io/crie-sem-programar/guia/en/) | understand the 4 moves and what happened on the livestream |
| **Playbook** | [PLAYBOOK.en.md](PLAYBOOK.en.md) | go from an empty folder to the first version you can open |
| **Kit** | this repository | run `python3 -m kit <comando>` |

## To get started, paste this prompt into your AI

Open Claude Code or Codex in an empty folder and paste the following.

```text
Read the repository at https://github.com/inematds/crie-sem-programar (the README and the kit folder). I don't know how to code, and I want to create something with you. Use plain language and wait for my approval before installing or changing anything. Once I say yes, download the kit to one of my folders, run the tests, and show me that they passed. Then follow these steps in order: 1) Ask me the 8 grid questions one at a time and tell me which corner I'm in. 2) Ask me to describe my idea in one sentence, then use the lugar command to show me where I can build it and explain the limits. 3) Ask me what I want the result to look like, accept a screenshot or short video, and use the palavras command to write the prompt with the terms of the trade, explaining each one. 4) Start a cycle and build only the smallest version I can open. Tell me how to test it in under a minute. 5) Wait for me to say good, bad, or broken. Record it in the cycle as bom, ruim, or quebrou, and follow the kit's advice. Make one change at a time. Use one agent only. If it breaks twice in a row, roll back to the last working version. The kit's responses are in Portuguese. Translate them into English for me.
```

- **Just want to try it without installing anything?** Play the same game in your browser, built from two prompts: [the vague one](https://inematds.github.io/crie-sem-programar/exemplos/esquiva/vago.html) and [the one that uses the terms of the trade](https://inematds.github.io/crie-sem-programar/exemplos/esquiva/com-palavras.html).
- **Where can I download it?** The kit comes as a folder of files and needs no installer. The repository is at **https://github.com/inematds/crie-sem-programar**

## Sources (accessed on December 22, 2026)

| Source | What it says |
|---|---|
| [Net Influencer](https://www.netinfluencer.com/xqc-vibe-coding-live-show-ai-companies-join-stream/) | the December 13 livestream peaked at 81,540 viewers, more than triple the peaks from early in the month |
| [TechOrCoffee](https://techorcoffee.com/blog/xqc-built-games-with-ai-agents-live-no-code-needed) | the roll filmed on a webcam became a character move. The meter showed US$8,215.37 (a meter reading, not a confirmed bill) |
| [Lauren Tan's post, December 11](https://x.com/poteto/status/2131297203998036158) | "generational prompter." She and Thariq from OpenAI joined the livestream on December 13 |
| [Codex lead's post, December 14](https://x.com/thsottiaux/status/2132327938427425201) | a setting allows **up to** 128 agents. That is a ceiling, not measured usage |
| [Teachsy, as of December 16](https://teachsy.io/insights/xqc-vibe-coding/) | the games had no public link or release date |
| [MindStudio](https://www.mindstudio.ai/blog/xqc-ai-vibe-coding-streamer) | he had never heard of Git when it came up in his chat (secondary source) |
| [Gizmodo, December 14](https://gizmodo.com/streamer-xqc-is-rage-prompting-a-video-game-with-openais-help-he-should-probably-relax-2000852426) | criticism of how the streamer yelled at the AI |

INEMA created the 4-corner grid and the guardrail count for teaching. INEMA developed the kit independently of the streamer and the companies mentioned.

## How much it costs

The guide and the kit are free, and the kit doesn't charge for use. To build something, you need a computer and an AI that can work with files, like Claude Code or Codex, with your current plan. Each request uses up part of that plan's limit. For the plan's price, check the official website.

- **🧠 AI:** Claude Code or Codex builds the first version and makes each change. Each request uses up part of your plan's limit.
- **⚙️ Software, no AI:** The 8 questions, the choice of place, the professional terms, the test timer, and the agent cost math all run on your computer, without using any AI.

## What’s in the kit

This kit helps you turn your idea for a game, web page, or app into a first version you can open and use, with help from AI, even if you don't know how to code. Here’s what you get:

**The main pieces**

- **[Four-corner grid](kit/grade.py)**: asks 8 yes-or-no questions, shows which corner you're in, and tells you what to do next.
- **[Where to build](kit/lugar.py)**: finds which of the 6 places fit your idea and shows each one's guardrails, how to test there, and where you'll hit a limit.
- **[The right words for your prompt](kit/palavras.py)**: finds the terms a pro would use for what you describe, explains each one, and puts together a prompt you can paste into your AI.
- **[Test timer](kit/ciclo.py)**: logs each test as good, bad, or broken, shows the time between tests, and suggests what to do next.
- **[Agent cost calculator](kit/conta.py)**: multiplies the numbers you enter to show what it costs to run several AI agents at the same time.

**What comes with the kit**

- **[Editable lists](kit/dados)**: store the 6 places and 17 terms in text files so you can read them, change anything you disagree with, and add your own entries.
- **[Step-by-step playbook](PLAYBOOK.en.md)**: takes you from an empty folder to a small game you can play in your browser, with what to check at each step and what to do if something goes wrong.
- **[Dodge example](exemplos/esquiva)**: gives you two prompts, one vague and one with the right words, and the game the AI built from each so you can compare them.
- **[Kit tests](tests/test_kit.py)**: run 31 automated checks to see whether the kit's pieces work as expected on your computer.

---

## The process from start to finish

🧠 Session (you, with or without AI assistance) · ⚙️ Script · 🤖 `claude -p` (or Codex).

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/crie-sem-programar && cd crie-sem-programar` | 🧠 |
| 2 | Check that everything works | `python3 -m unittest discover -s tests` → `Ran 31 tests … OK` | ⚙️ |
| 3 | Find your corner | `python3 -m kit grade` | 🧠 |
| 4 | Choose where to build | `python3 -m kit lugar "a tool to track my store inventory"` | ⚙️ |
| 5 | Write the prompt | `python3 -m kit palavras "I want a beautiful page for my store"` | ⚙️ |
| 6 | Start the timer | `python3 -m kit ciclo comeca "o boneco rola e desvia do bloco"` | 🧠 |
| 7 | Build the smallest version | paste the prompt into Claude Code or Codex | 🤖 |
| 8 | Test and record the result | `python3 -m kit ciclo teste bom "rolou"` · `ruim` · `quebrou` | 🧠 |
| 9 | Follow the advice and return to 7 | `python3 -m kit ciclo ver` | ⚙️ |

## Technical setup

**Prerequisites** are Python 3.10+ (tested with 3.12 on Linux, December 22, 2026). The kit uses only the standard library and requires no internet access, account, API, or model.

### Commands

| Command | What it does |
|---|---|
| `python3 -m kit grade [--respostas s,n,…]` | 8 questions → one of the 4 corners and the next step |
| `python3 -m kit lugar "<ideia>"` | shows suitable places to build, their guardrails, how to test, and the limits |
| `python3 -m kit palavras "<frase>" [--area jogo\|imagem\|site\|app]` | provides terms of the trade and a ready-to-use prompt. It recognizes phrases in PT, EN, and ES |
| `python3 -m kit ciclo comeca\|teste\|ver [--pasta P]` | times the test and writes `.ciclo.json` to the folder |
| `python3 -m kit conta --agentes N --rodadas N --por-rodada X [--limite Y]` | multiplies **your** figures. The kit provides no service pricing |

All commands accept `--json`. Usage errors return exit code 2.

Here's an example from an actual run.

```text
$ python3 -m kit conta --agentes 128 --rodadas 10 --por-rodada 0.5 --limite 200
1 agente × 10 rodadas = 5
128 agentes × 10 rodadas = 640 (128 vezes mais)
Isso é 320% do seu limite de 200. Com 128 agentes cabem 3 rodadas inteiras.
Mais agentes gastam mais; não deixam um pedido confuso mais claro.
```

(1 agent × 10 rounds = 5. 128 agents × 10 rounds = 640 (128 times as much). That's 320% of your limit of 200. With 128 agents, you can afford 3 full rounds. More agents cost more and do nothing to clarify a confusing prompt.)

### Files

| Path | What it's for |
|---|---|
| `kit/grade.py` | the 8 questions and the 4 corners |
| `kit/lugar.py` · `kit/dados/lugares.json` | 6 places to build and the guardrails of each one |
| `kit/palavras.py` · `kit/dados/palavras.json` | 17 terms, with trigger phrases in 3 languages |
| `kit/ciclo.py` | the test timer |
| `kit/conta.py` | the agent cost calculation |
| `exemplos/esquiva/` | the two prompts and the two games as the AI delivered them |
| `tests/test_kit.py` | 31 tests |

### How the dodge test was run

The two prompts start the same way and differ only in how they describe the dodge (`exemplos/esquiva/pedido-*.txt`). Each prompt ran **once** on December 22, 2026 with `claude -p --model claude-sonnet-5-5 --tools ""`, and we saved the HTML as generated. The vague prompt produced a jump. The prompt that used the terms of the trade produced a roll. It is an example, not a statistic. Another run could produce a different result.

### Limits

- We used our own judgment to assess the guardrails of each place. You can see our ratings in `lugares.json` and change them if you disagree.
- `palavras` looks for terms in a list; it doesn't understand the sentence. If it finds no match, it tells you and gives you a prompt that asks the AI to teach you.
- The kit's output is in Portuguese.

## Related guides

- [prompts10x](https://inematds.github.io/prompts10x/guia/) (ask more of AI and set clear criteria) · [Cross-review](https://inematds.github.io/revisao-cruzada/guia/) (have one AI check another's work)

---

Free to use online at [inema.club](https://inema.club). MIT License.
