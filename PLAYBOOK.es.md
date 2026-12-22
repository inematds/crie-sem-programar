# Playbook: de la carpeta vacía a la primera versión que abre

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. Lo que vas a construir

Un juego pequeño que abre en el navegador, hecho por una IA a partir de tu pedido, con un registro de cada prueba. Al final reemplazas el juego por tu propia idea y repites el proceso.

```text
idea ──▶ lugar ──▶ palabras ──▶ la IA construye ──▶ tú pruebas ──┬─ bom ──────▶ guardas una copia ───────┐
                                      ▲                        ├─ ruim ─────▶ pides 1 corrección ──────┤
                                      │                        └─ quebrou 2x ▶ vuelves a la última buena
                                      └────────────────────────────────────────────────────────────────┘
```

## 2. Antes de empezar

| Qué necesitas | Cómo verificarlo | Costo (22/12/2026) |
|---|---|---|
| Python 3.10 o más reciente | `python3 --version` | gratis |
| Git (guarda las versiones del proyecto) | `git --version` | gratis |
| Claude Code, con la sesión ya iniciada | `claude --version` | el plan que ya tienes |
| Un navegador y un teclado | — | — |

Probado en Linux. Las salidas del kit Crea sin programar están en portugués. Si usas Codex, reemplaza el comando del paso 5 por el bloque indicado ahí.

## 3. La estructura final de carpetas

```text
crie/
├── crie-sem-programar/     el kit, descargado de GitHub
└── meu-jogo/
    ├── pedido.txt          lo que le pides a la IA
    ├── jogo.html           la versión actual
    ├── jogo-bom.html       la última versión buena
    └── .ciclo.json         el registro de las pruebas (lo crea el kit)
```

## 4. Pasos

### Paso 1: descargar el kit · 🧠 tú

```bash
mkdir crie && cd crie
git clone https://github.com/inematds/crie-sem-programar
mkdir meu-jogo
cd crie-sem-programar
python3 -m unittest discover -s tests
```

**Verifica** que la última línea sea `OK` (correcto), después de `Ran 31 tests` (se ejecutaron 31 pruebas). Quédate en esta carpeta. Todos los comandos de abajo se ejecutan desde aquí.

### Paso 2: descubrir tu esquina · 🧠 tú

```bash
python3 -m kit grade
```

Responde las 8 preguntas con `s` (sí) o `n` (no). **Verifica** que aparezca un cuadro con un punto `●` y la línea `Próximo passo` (Siguiente paso).

### Paso 3: elegir el lugar · ⚙️ script

```bash
python3 -m kit lugar "um jogo simples de navegador"
```

**Verifica** que la primera opción de la lista sea `Uma página só (arquivo HTML)` (Una sola página [archivo HTML]). Ahí vamos a construir el juego.

### Paso 4: preparar el pedido · ⚙️ script + 🧠 tú

```bash
python3 -m kit palavras "a esquiva precisa ficar boa" --area jogo
```

**Verifica** que aparezcan `dodge roll com i-frames` (voltereta evasiva con fotogramas de invulnerabilidad) y un pedido listo para usar. Ahora guarda el pedido completo, que combina ese término con el resto del juego.

```bash
cat > ../meu-jogo/pedido.txt <<'FIM'
Crea un juego 2D con vista lateral en un solo archivo HTML (canvas de 960x540, sin bibliotecas externas y sin sonido).
Un personaje azul está en una arena. Los bloques rojos vienen desde la derecha por el suelo. Usa las flechas para moverte y la barra espaciadora para esquivar.
La esquiva es una voltereta (dodge roll) de 170 px en 320 ms con un giro completo, invulnerabilidad entre los 40 y los 280 ms y 120 ms de recuperación.
Muestra un marcador en español con la cantidad de bloques esquivados y de choques.
Responde ÚNICAMENTE con el HTML completo, sin explicaciones y sin delimitadores de bloque de código.
FIM
python3 -m kit ciclo comeca "o boneco rola e desvia do bloco" --pasta ../meu-jogo
```

**Verifica** que aparezcan `Meta: o boneco rola e desvia do bloco` (Objetivo: el personaje rueda y esquiva el bloque) y `Testes: 0` (Pruebas: 0).

### Paso 5: la IA construye · 🤖 Claude Code

```bash
claude -p --tools "" < ../meu-jogo/pedido.txt > ../meu-jogo/jogo.html
head -c 15 ../meu-jogo/jogo.html
```

Tarda de uno a tres minutos. **Verifica** que aparezca `<!DOCTYPE html>`. Si aparece otra cosa, consulta la sección 6.

Con Codex:

No probamos este comando; el de Claude Code sí.

```bash
codex exec --skip-git-repo-check -s read-only -o ../meu-jogo/jogo.html - < ../meu-jogo/pedido.txt
```

### Paso 6: probar de verdad · 🧠 tú

Abre `meu-jogo/jogo.html` con doble clic. Muévete con las flechas y presiona la barra espaciadora cuando llegue el bloque. Después anota lo que viste: `bom` (bien), `ruim` (mal) o `quebrou` (se rompió).

```bash
python3 -m kit ciclo teste bom "rolou e passou pelo bloco" --pasta ../meu-jogo
cp ../meu-jogo/jogo.html ../meu-jogo/jogo-bom.html
```

**Verifica** que aparezcan `1. bom · rolou e passou pelo bloco` (1. bien · rodó y pasó el bloque) y la línea `Agora:` (Ahora:) con el consejo. Haz la copia solo si el resultado de la prueba fue `bom`.

### Paso 7: un cambio a la vez · 🤖 + 🧠

Escribe solo el cambio y envíalo junto con el juego actual.

```bash
{ echo "Cambia solo esto en el juego de abajo: los bloques van un 5% más rápido cada 20 segundos, hasta el doble de la velocidad. Responde ÚNICAMENTE con el HTML completo, sin delimitadores de bloque de código."; cat ../meu-jogo/jogo.html; } > ../meu-jogo/mudanca.txt
claude -p --tools "" < ../meu-jogo/mudanca.txt > ../meu-jogo/novo.html
mv ../meu-jogo/novo.html ../meu-jogo/jogo.html
```

Prueba y anota el resultado como en el paso 6. **Verifica** que aumente el número de pruebas y aparezca el tiempo promedio entre ellas.

### Paso 8: ¿se rompió dos veces? Vuelve a la última versión buena · 🧠 tú

```bash
cp ../meu-jogo/jogo-bom.html ../meu-jogo/jogo.html
python3 -m kit ciclo ver --pasta ../meu-jogo
```

**Verifica** que el juego vuelva a abrir como en la última versión buena.

## 5. Tareas automáticas y seguimiento

No hay nada agendado: tú inicias cada ronda. El registro queda en `meu-jogo/.ciclo.json`. Para empezar con otra idea, usa otra carpeta.

## 6. Si algo sale mal

| Qué aparece | Cómo corregirlo |
|---|---|
| El archivo empieza con tres acentos graves o con una frase | repite el paso 5. Si vuelve a ocurrir, borra del archivo todo lo que esté antes de `<!DOCTYPE` y después de `</html>` |
| Pantalla en blanco en el navegador | anota `quebrou`, pide "la pantalla quedó en blanco, corrige solo eso" y adjunta el archivo, como en el paso 7 |
| El movimiento salió diferente de lo que querías | falta un término. Ejecuta `palavras` otra vez o describe un video corto del movimiento |
| `erro: já existe um ciclo nesta pasta` (error: ya existe un ciclo en esta carpeta) | ya empezaste ahí. Usa `ciclo ver` o crea otra carpeta |
| `erro: o resultado é bom, ruim ou quebrou` (error: el resultado es bien, mal o se rompió) | la primera palabra después de `teste` debe ser `bom`, `ruim` o `quebrou` |

## 7. Próximos pasos

- Reemplaza el juego por tu propia idea y repite los pasos 3 y 4 con ella.
- Si falta un término de tu oficio, agrégalo a `kit/dados/palavras.json` y luego ejecuta las pruebas.
- ¿Vas a manejar dinero, contraseñas o datos de clientes? Pídele a alguien del área que lo revise antes de abrirlo al público.
