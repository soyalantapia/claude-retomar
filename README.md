# retomar

**Pick up any Claude Code chat where it stopped — from another account, another window, or after the context ran out.**

*[Español más abajo](#español)*

---

## The problem

You use more than one Claude account. One runs out of usage in the middle of a long chat, you switch to another account… and the new chat knows nothing. You end up pasting summaries, re-explaining decisions, and hoping nothing gets done twice.

## What it does

`/retomar` is a [Claude Code skill](https://docs.claude.com/en/docs/claude-code/skills). Type it in any new chat:

1. In the Claude desktop app it shows a **form with your recent chats**: tick one or several and press the button. **Each one opens in a new session of its own, in parallel** — never in the chat where you typed `/retomar` — and shows up in your chat list. Not there? Type a word in the form and it shows only the chats that match, out of all of them. Elsewhere it shows your **last 20 chats** as text (say **"more"** for the next 20, or `/retomar billing` to search).
2. Each new session builds a **brief** of that chat and reads it end to end before answering:
   - every message you wrote and every answer you gave, in full;
   - what Claude did: files changed, commands, and **everything that went out, with its full text** (messages, emails, deploys, commits, calendar events, deletions);
   - the **real working folder** and git branch, then and now;
   - **what happened after**: later commits, uncommitted changes, and later chats on the same topic (it warns you if the topic continued elsewhere);
   - forks of the chat and chats it continues.
4. It checks the folder's `CLAUDE.md`, memories and current files, verifies what it can (without sending anything), and tells you **where you left off, what's done, what's pending and the open question**.
5. Then it carries on as if it were the same chat — same role, same rules, same corrections.

**Safety rule built in:** an approval from the old chat ("send it", "ship it") never counts in the new one. Anything that leaves your computer is shown again and waits for a fresh OK.

## Why it works across accounts

Claude Code stores every chat as a local file in `~/.claude/projects`. Every account and every window of the desktop app on the same computer reads that same folder, so a chat from one account can be read from another. Nothing is uploaded anywhere: the script only reads local files and runs read-only `git`.

> This is not an account rotator. It does not switch accounts or bypass usage limits — you choose which account to use, as always. It only makes sure the new chat knows everything the old one knew.

## Install

Requires Claude Code (desktop app, CLI or IDE extension) and Python 3.8+.

**macOS or Linux** — paste this in the Terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.sh | sh
```

**Windows** — paste this in PowerShell:

```powershell
irm https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.ps1 | iex
```

Or by hand: copy `skill/retomar/` to `~/.claude/skills/retomar/`.

Then, in any Claude Code chat: `/retomar`

## Use

| You type | What happens |
|---|---|
| `/retomar` | Last 20 chats |
| `more` | The next 20 |
| `/retomar billing` | Chats with that word, title matches first (add `--deep` to search inside every chat) |
| a number | Claude reads that chat whole and picks it up |

The script can also be used on its own:

```bash
python3 ~/.claude/skills/retomar/retomar.py list [--page N] [--per 20] [--search "words"] [--deep]
python3 ~/.claude/skills/retomar/retomar.py read <number | session id or its first 8 characters>
python3 ~/.claude/skills/retomar/retomar.py clean [--older-than DAYS]
python3 ~/.claude/skills/retomar/retomar.py form [--lang en|es] [--search "words"]   # the form
python3 ~/.claude/skills/retomar/retomar.py picker [--lang en|es]                    # clickable list with live search
```

## Updates

retomar updates itself: at most once a day, when you run `/retomar`, it checks GitHub for a newer version and installs it. It only installs a file that runs, and if your `SKILL.md` was customized (it no longer has the `<!-- retomar:managed -->` line), it keeps yours and updates only the script. To update right now: `python3 ~/.claude/skills/retomar/retomar.py update`. To turn automatic updates off: set `RETOMAR_NO_UPDATE=1`.

## Privacy

- Your chats never leave your computer. The only network request is the daily update check, which downloads retomar itself from GitHub.
- The briefs are saved in `~/.claude/retomar/` on your computer. They contain your conversations, including any secret you ever pasted into a chat or a command. Treat that folder like `~/.claude/projects`. Delete them with `retomar.py clean` (or `clean --older-than 30`): they are rebuilt on demand.

## Compatibility and limits

- macOS, Linux and Windows. Python 3.8+. On Windows, install Python from python.org and tick "Add python.exe to PATH" in the installer. git is optional (without it, the brief lists changed files instead of commits).
- It sees the chats of this computer and this user. If you keep accounts apart with `CLAUDE_CONFIG_DIR`, set `RETOMAR_PROJECTS` to all their `projects` folders, separated by `:` (Windows: `;`).
- Cloud and remote sessions are not on your computer, so they are not listed.
- The first `/retomar` reads all your chats once and may take a few seconds; after that it is cached.
- It reads Claude Code's local chat format, which is not a public API and may change.
- Chats from other computers are not there unless you sync `~/.claude/projects`.
- Very long chats produce long briefs; Claude reads them in parts.

## Tests

```bash
python3 -m unittest discover tests
```

## License

MIT

---

## Español

**Retomá cualquier chat de Claude Code donde quedó: desde otra cuenta, otra ventana o cuando se terminó el contexto.**

### El problema

Usás más de una cuenta de Claude. Una se queda sin cupo en medio de un chat largo, pasás a otra… y el chat nuevo no sabe nada. Terminás pegando resúmenes, volviendo a explicar decisiones y rezando para que nada se haga dos veces.

### Qué hace

`/retomar` es una habilidad (skill) de Claude Code. La escribís en cualquier chat nuevo:

1. En la app de escritorio de Claude te muestra un **formulario con tus chats recientes**: marcás uno o varios y tocás el botón. **Cada uno se abre en una sesión nueva, en paralelo**, nunca en el chat donde escribiste `/retomar`, y aparece en tu lista de chats. ¿No está? Escribís una palabra en el formulario y te muestra solo los que coinciden, de todos. En otros lados te muestra tus **últimos 20 chats** en texto (decís **«más»** para los siguientes, o `/retomar facturación` para buscar).
2. Cada sesión nueva arma un **expediente** de ese chat y lo lee entero antes de contestar:
   - todo lo que escribiste y todo lo que contestaste, completo;
   - lo que hizo Claude: archivos, comandos y **todo lo que salió, con el texto completo** (mensajes, mails, publicaciones, commits, eventos, borrados);
   - la **carpeta de trabajo real** y la rama de git, de ese momento y de hoy;
   - **lo que pasó después**: commits nuevos, cambios sin guardar y chats posteriores del mismo tema (te avisa si el tema siguió en otro lado);
   - las bifurcaciones del chat y los chats que continúa.
4. Revisa el `CLAUDE.md` de la carpeta, las memorias y cómo están los archivos hoy, comprueba lo que puede (sin mandar nada) y te dice **dónde quedaron, qué está hecho, qué falta y qué pregunta quedó abierta**.
5. Después sigue como si fuera el mismo chat: el mismo rol, las mismas reglas, las mismas correcciones tuyas.

**Regla de seguridad incluida:** un «mandalo» o «dale» del chat viejo nunca vale en el nuevo. Todo lo que sale de tu computadora se vuelve a mostrar y espera un OK nuevo.

### Por qué funciona entre cuentas

Claude Code guarda cada chat como un archivo en `~/.claude/projects`. Todas las cuentas y todas las ventanas de la app de escritorio en la misma computadora leen esa carpeta, así que un chat de una cuenta se puede leer desde otra. No se sube nada a ningún lado: el script solo lee archivos de tu compu y usa `git` en modo lectura.

> No rota cuentas ni esquiva los límites de uso. Vos elegís qué cuenta usar, como siempre. Solo se asegura de que el chat nuevo sepa todo lo que sabía el viejo.

### Instalar

Hace falta Claude Code (app de escritorio, terminal o extensión del editor) y Python 3.8 o más nuevo.

**Mac o Linux:** pegá esto en la Terminal.

```bash
curl -fsSL https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.sh | sh
```

**Windows:** pegá esto en PowerShell.

```powershell
irm https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.ps1 | iex
```

Después, en cualquier chat de Claude Code: `/retomar`

### Se actualiza solo

Una vez por día, cuando usás `/retomar`, se fija en GitHub si hay una versión nueva y la instala. Solo instala un archivo que funciona, y si cambiaste tu `SKILL.md`, respeta el tuyo y actualiza solo el script. Para actualizar ya: `python3 ~/.claude/skills/retomar/retomar.py actualizar`. Para apagarlo: `RETOMAR_NO_UPDATE=1`.

### Privacidad

- Los expedientes quedan en `~/.claude/retomar/`, en tu computadora. Tienen tus conversaciones, incluida cualquier clave que alguna vez pegaste en un chat o un comando. Cuidá esa carpeta como cuidás `~/.claude/projects`. Se borran con `retomar.py limpiar` y se vuelven a armar solos.

### Compatibilidad

- Mac, Linux y Windows, con Python 3.8 o más nuevo. git es opcional. En Windows, instalá Python desde python.org y tildá «Add python.exe to PATH» en el instalador.
- Ve los chats de esta computadora y este usuario. Si separás las cuentas con `CLAUDE_CONFIG_DIR`, poné en `RETOMAR_PROJECTS` todas sus carpetas `projects`, separadas por `:` (en Windows, `;`).
- Las sesiones en la nube o remotas no están en tu computadora, así que no aparecen.
- Tus chats nunca salen de tu computadora. Lo único que se conecta a internet es la actualización diaria, que baja retomar desde GitHub.

### Licencia

MIT
