# 🎮 Crea sin programar

[![Crea sin programar: cuatro movimientos para que tú también crees con IA](guia/assets/banner-es.jpg)](https://inematds.github.io/crie-sem-programar/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Un kit gratuito para quien tiene una idea para un juego, una página o una aplicación y nunca ha programado. En diciembre de 2026, un streamer que no sabía qué era Git creó juegos con IA en vivo, y varios ingenieros de empresas de IA se sumaron para ayudar. El kit reúne los cuatro movimientos que funcionaron: mostrar lo que quieres, elegir un lugar con rieles (ya trae piezas listas y contiene los errores), usar las palabras del oficio y probar cada pocos minutos. Para usarlo, necesitas una computadora y una IA que pueda trabajar con archivos, como Claude Code o Codex.

## 📖 Guía de uso

Guía completa (página de presentación y paso a paso): **https://inematds.github.io/crie-sem-programar/guia/es/**

## Tres perspectivas

| Perspectiva | Dónde | Para qué |
|---|---|---|
| **Roadmap (ruta)** | [la guía](https://inematds.github.io/crie-sem-programar/guia/es/) | entender los 4 movimientos y qué ocurrió de verdad en la transmisión |
| **Playbook** | [PLAYBOOK.es.md](PLAYBOOK.es.md) | pasar de una carpeta vacía a la primera versión que puedes abrir |
| **Kit** | este repositorio | ejecutar `python3 -m kit <comando>` |

## Para empezar: pega este pedido en tu IA

Abre Claude Code o Codex en una carpeta vacía y pega lo siguiente:

```text
Lee el repositorio https://github.com/inematds/crie-sem-programar (el README y la carpeta kit). No sé programar y quiero crear algo contigo. Habla con palabras sencillas y no instales ni cambies nada hasta que te diga que sí. Cuando te diga que sí, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Luego sigue este orden: 1) hazme las 8 preguntas de la cuadrícula, una a la vez, y dime en qué esquina estoy; 2) pídeme que te cuente mi idea en una frase y usa el comando lugar para mostrarme dónde construirla, con los límites; 3) pregúntame cómo quiero que quede, acepta una captura de pantalla o un video corto, y usa el comando palavras para armar el pedido con los términos del oficio y explicarme cada uno; 4) inicia un ciclo y construye solo la versión más pequeña que pueda abrir, y dime cómo probarla en menos de un minuto; 5) espera a que te responda bien, mal o se rompió. Regístralo en el ciclo como bom, ruim o quebrou, en ese orden, y sigue el consejo del kit. Haz un cambio a la vez. Usa un solo agente. Si se rompe dos veces seguidas, vuelve a la última versión buena. Las respuestas del kit están en portugués. Tradúcelas al español para mí.
```

- **¿Solo quieres ver cómo funciona sin instalar nada?** Prueba en el navegador las dos versiones del mismo juego, hechas con dos pedidos: [el vago](https://inematds.github.io/crie-sem-programar/exemplos/esquiva/vago.html) y [el que usa las palabras del oficio](https://inematds.github.io/crie-sem-programar/exemplos/esquiva/com-palavras.html).
- **¿Dónde lo descargo?** El kit viene en una carpeta de archivos y no requiere instalador. Repositorio: **https://github.com/inematds/crie-sem-programar**

## Fuentes (consultadas el 22/12/2026)

| Fuente | Qué dice |
|---|---|
| [Net Influencer](https://www.netinfluencer.com/xqc-vibe-coding-live-show-ai-companies-join-stream/) | pico de 81,540 espectadores en la transmisión del 13/12, más del triple de los picos de principios de mes |
| [TechOrCoffee](https://techorcoffee.com/blog/xqc-built-games-with-ai-agents-live-no-code-needed) | la voltereta grabada con la cámara web se convirtió en un movimiento del personaje; el medidor marcaba US$ 8,215.37 ("es la lectura de un medidor, no una factura confirmada") |
| [Publicación de Lauren Tan, 11/12](https://x.com/poteto/status/2131297203998036158) | "generational prompter"; ella y Thariq, de OpenAI, se sumaron a la transmisión del 13/12 |
| [Publicación del líder de Codex, 14/12](https://x.com/thsottiaux/status/2132327938427425201) | ajuste que habilita **hasta** 128 agentes; la cifra es el máximo, no cuántos se usaron |
| [Teachsy, situación al 16/12](https://teachsy.io/insights/xqc-vibe-coding/) | los juegos aún no tenían enlace público ni fecha |
| [MindStudio](https://www.mindstudio.ai/blog/xqc-ai-vibe-coding-streamer) | nunca había oído hablar de Git cuando salió el tema en su chat (fuente secundaria) |
| [Gizmodo, 14/12](https://gizmodo.com/streamer-xqc-is-rage-prompting-a-video-game-with-openais-help-he-should-probably-relax-2000852426) | crítica a la forma en que le gritaba a la IA |

La cuadrícula de las 4 esquinas y el conteo de rieles son esquemas de INEMA para enseñar. El kit no es del streamer ni de las empresas citadas.

## Cuánto cuesta

La guía y el kit son gratuitos, y el kit no cobra por uso. Para crear, necesitas una computadora y una IA que pueda modificar archivos, como Claude Code o Codex, con el plan que ya tienes. Cada pedido gasta el límite de ese plan. El precio del plan, revísalo en el sitio oficial.

- **🧠 IA:** Claude Code o Codex crea la primera versión y hace cada cambio. Cada pedido gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Las 8 preguntas, la elección del lugar, las palabras del oficio, el reloj de la prueba y la cuenta de los agentes funcionan en tu computadora, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a llevar tu idea para un juego, una página o una aplicación a una primera versión que abre y funciona, con ayuda de una IA, aunque no sepas programar. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Mapa de las 4 esquinas](kit/grade.py)**: te hace 8 preguntas de sí o no, te muestra en qué esquina estás y te dice cuál es el próximo paso.
- **[Elección del lugar](kit/lugar.py)**: busca entre 6 lugares los que sirven para tu idea y te muestra qué rieles tiene cada uno, cómo probar y cuál es su límite.
- **[Palabras del oficio](kit/palavras.py)**: identifica en tu frase los términos que usaría un profesional, te explica cada uno y arma un pedido que puedes pegar en la IA.
- **[Reloj de pruebas](kit/ciclo.py)**: anota el resultado de cada prueba (bien, mal o se rompió), te muestra cuánto tiempo pasó entre una y otra y te recomienda qué hacer ahora.
- **[Calculadora de costos de agentes](kit/conta.py)**: multiplica los números que ingresas y te muestra cuánto gastan varios agentes, que son IAs que trabajan al mismo tiempo.

**Lo que viene incluido**

- **[Listas que puedes editar](kit/dados)**: guardan los 6 lugares y los 17 términos en archivos de texto para que los leas, cuestiones lo que dicen y hagas tus propios aportes.
- **[Playbook paso a paso](PLAYBOOK.es.md)**: te lleva de una carpeta vacía a un juego pequeño que puedes abrir en el navegador, con indicaciones sobre qué revisar en cada paso y qué hacer si algo sale mal.
- **[Ejemplo de la esquiva](exemplos/esquiva)**: incluye dos pedidos, uno vago y otro con las palabras adecuadas, y el juego que entregó la IA para cada uno, para que puedas compararlos.
- **[Pruebas del kit](tests/test_kit.py)**: comprueban con 31 verificaciones automáticas que las piezas del kit respondan como deberían en tu computadora.

---

## El proceso, de principio a fin

Quién lo hace: 🧠 sesión (tú, con o sin la ayuda de la IA) · ⚙️ script · 🤖 `claude -p` (o Codex).

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/crie-sem-programar && cd crie-sem-programar` | 🧠 |
| 2 | Comprobar que todo funcione | `python3 -m unittest discover -s tests` → `Ran 31 tests … OK` (Se ejecutaron 31 pruebas … OK) | ⚙️ |
| 3 | Descubrir tu esquina | `python3 -m kit grade` | 🧠 |
| 4 | Elegir el lugar | `python3 -m kit lugar "un control de inventario para mi tienda"` | ⚙️ |
| 5 | Armar el pedido | `python3 -m kit palavras "quiero una página bonita para mi tienda"` | ⚙️ |
| 6 | Poner en marcha el reloj | `python3 -m kit ciclo comeca "o boneco rola e desvia do bloco"` | 🧠 |
| 7 | Construir la versión más pequeña | pega el pedido en Claude Code o Codex | 🤖 |
| 8 | Probar y anotar | `python3 -m kit ciclo teste bom "rolou"` (bien) · `ruim` (mal) · `quebrou` (se rompió) | 🧠 |
| 9 | Seguir la recomendación y volver al 7 | `python3 -m kit ciclo ver` | ⚙️ |

## Instalación técnica

**Requisitos previos:** Python 3.10+ (probado con 3.12 en Linux, 22/12/2026). El kit solo usa la biblioteca estándar y funciona sin internet, cuenta, API ni modelo.

### Comandos

| Comando | Qué hace |
|---|---|
| `python3 -m kit grade [--respostas s,n,…]` | 8 preguntas → una de las 4 esquinas y el siguiente paso |
| `python3 -m kit lugar "<ideia>"` | muestra qué lugares sirven, qué rieles tiene cada uno, cómo probar y cuál es el límite |
| `python3 -m kit palavras "<frase>" [--area jogo\|imagem\|site\|app]` | ofrece términos del oficio y un pedido listo para usar; reconoce frases en PT, EN y ES |
| `python3 -m kit ciclo comeca\|teste\|ver [--pasta P]` | reloj de las pruebas; guarda `.ciclo.json` en la carpeta |
| `python3 -m kit conta --agentes N --rodadas N --por-rodada X [--limite Y]` | multiplica **tus** números; el kit no incluye precios de servicios |

Todos aceptan `--json`. Si hay un error de uso, el comando sale con el código 2.

Ejemplo real:

```text
$ python3 -m kit conta --agentes 128 --rodadas 10 --por-rodada 0.5 --limite 200
1 agente × 10 rodadas = 5
128 agentes × 10 rodadas = 640 (128 vezes mais)
Isso é 320% do seu limite de 200. Com 128 agentes cabem 3 rodadas inteiras.
Mais agentes gastam mais; não deixam um pedido confuso mais claro.
```

(1 agente × 10 rondas = 5  
128 agentes × 10 rondas = 640 (128 veces más)  
Eso equivale al 320% de tu límite de 200. Con 128 agentes puedes hacer 3 rondas completas.  
Más agentes gastan más; no aclaran un pedido confuso.)

### Archivos

| Ruta | Para qué |
|---|---|
| `kit/grade.py` | las 8 preguntas y las 4 esquinas |
| `kit/lugar.py` · `kit/dados/lugares.json` | 6 lugares y los rieles de cada uno |
| `kit/palavras.py` · `kit/dados/palavras.json` | 17 términos, con expresiones que los activan en 3 idiomas |
| `kit/ciclo.py` | el reloj de las pruebas |
| `kit/conta.py` | el cálculo del gasto de los agentes |
| `exemplos/esquiva/` | los dos pedidos y los dos juegos, tal como los entregó la IA |
| `tests/test_kit.py` | 31 pruebas |

### Cómo se hizo la prueba de la esquiva

Los dos pedidos tienen el mismo comienzo y solo cambia la frase sobre la esquiva (`exemplos/esquiva/pedido-*.txt`). Cada uno se ejecutó **una vez**, el 22/12/2026, con `claude -p --model claude-sonnet-5-5 --tools ""`, y el HTML se guardó sin retoques. El pedido vago produjo un salto y el que usó las palabras del oficio produjo la voltereta. Es un ejemplo, no una estadística: otra ronda puede dar un resultado distinto.

### Límites

- Los rieles de cada lugar reflejan nuestro criterio y están a la vista en `lugares.json`. Si no estás de acuerdo, puedes cambiarlos.
- `palavras` busca términos en una lista; no entiende la frase. Cuando no reconoce ninguno, te avisa y te da un pedido que puedes usar para que la IA te enseñe.
- Las respuestas del kit aparecen en portugués.

## Guías relacionadas

- [prompts10x](https://inematds.github.io/prompts10x/guia/) (pídele más a la IA con criterios claros) · [Revisión cruzada](https://inematds.github.io/revisao-cruzada/guia/) (una IA revisa el trabajo de otra)

---

Gratis en [inema.club](https://inema.club), directo en internet. Licencia MIT.
