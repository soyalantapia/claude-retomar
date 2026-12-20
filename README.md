# retomar

**Seguí cualquier chat de Claude Code donde quedó, aunque se te haya terminado el cupo de esa cuenta.**

*[English below](#english)*

---

## El problema

Si usás Claude Code todos los días, en algún momento te pasa esto:

1. Estás en medio de un chat largo. Claude ya sabe todo: el proyecto, lo que decidiste, lo que le corregiste, lo que mandó y lo que falta.
2. Se termina el cupo de esa cuenta.
3. Entrás con otra cuenta, o abrís un chat nuevo, y **Claude no sabe nada.**

Para seguir tenés que copiar y pegar pedazos de la conversación, volver a explicar todo y rezar para que no se repita algo que ya estaba hecho, como mandar dos veces el mismo mensaje.

Lo mismo pasa cuando un chat se hace tan largo que Claude se queda sin memoria, o cuando querés seguir mañana algo que dejaste hoy.

## Lo que hace

Escribís **`/retomar`** en cualquier chat de Claude Code y aparece la lista de tus chats.

Marcás uno o varios, tocás el botón y **cada uno se abre en un chat nuevo que ya sabe todo**. Antes de contestarte, ese chat nuevo:

- **Lee la conversación entera:** todo lo que pediste, todo lo que contestaste y lo que corregiste.
- **Revisa lo que se hizo:** los archivos que cambió, los mensajes y mails que salieron, lo que se publicó, con el texto completo.
- **Mira qué pasó después:** si el tema siguió en otro chat, si hubo cambios en la carpeta, si alguien contestó un mensaje.
- **Te cuenta en qué quedaron**, qué está hecho, qué falta y cuál era la pregunta que había quedado abierta.

Y sigue como si fuera el mismo chat: con el mismo rol, las mismas reglas y las mismas correcciones tuyas.

**Una regla de seguridad que no se negocia:** si en el chat viejo dijiste «mandalo» o «dale», eso no vale en el nuevo. Todo lo que salga hacia afuera (un mensaje, un mail, publicar, borrar, pagar) te lo vuelve a mostrar y espera que digas que sí otra vez.

### Por qué funciona con varias cuentas

Claude Code guarda cada chat como un archivo en tu computadora, en la carpeta `.claude/projects`. Todas las cuentas que uses en esa misma computadora guardan los chats en esa misma carpeta. Por eso, desde cualquier cuenta, `/retomar` puede leer un chat que empezaste con otra.

> retomar **no cambia de cuenta ni esquiva los límites de uso**: vos elegís con qué cuenta seguir, como siempre. Lo que hace es que el chat nuevo sepa todo lo que sabía el viejo.

---

## Cómo instalarlo

Hace falta tener **Claude Code**: la app de escritorio de Claude (pestaña «Code»), la versión de la terminal o la extensión del editor. **No hace falta cuenta de GitHub ni saber programar.**

Elegí una de estas tres formas. La más fácil es la primera.

### Opción 1 · Pedíselo a Claude (la más fácil)

Abrí un chat nuevo en Claude Code, pegá este texto y mandalo:

```text
Instalá la habilidad retomar desde https://github.com/soyalantapia/claude-retomar
- Si mi computadora es Windows, corré en PowerShell (no en cmd): irm https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.ps1 | iex
- Si es Mac o Linux, bajá https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.sh a un archivo y corrélo con sh.
Antes de correrlo, leé el instalador y contame en una línea qué hace.
Si falta Python, o en Windows el comando python abre la Microsoft Store, explicame paso a paso cómo instalarlo desde python.org tildando "Add python.exe to PATH", y que después cierre y vuelva a abrir Claude Code.
Al terminar, comprobá que en mi carpeta de usuario exista .claude/skills/retomar con SKILL.md y retomar.py (en Mac ~/.claude/skills/retomar, en Windows C:\Users\<mi usuario>\.claude\skills\retomar).
Contame que se actualiza solo y cómo apagarlo, y recordame que /retomar funciona en un chat NUEVO (si no aparece, que cierre y vuelva a abrir Claude Code).
```

Claude te puede pedir permiso para correr el comando: decile que sí. Cuando termine, **abrí un chat nuevo** y escribí `/retomar` (en el mismo chat donde lo instalaste todavía no aparece).

### Opción 2 · Windows, a mano

**¿Qué es PowerShell?** Es una ventana de Windows donde se escriben comandos. Viene instalada en todas las computadoras con Windows.

1. **Instalá Python, si no lo tenés.** Entrá a [python.org/downloads](https://www.python.org/downloads/), bajá la versión para Windows y abrí el instalador. **Importante:** en la primera pantalla tildá la casilla **«Add python.exe to PATH»** y después tocá «Install Now».
2. **Abrí PowerShell.** Tocá la tecla de Windows, escribí `PowerShell` y abrí la que dice «Windows PowerShell». Ojo: no es la ventana negra que se llama «Símbolo del sistema» (cmd); ahí este comando no anda.
3. **Pegá esta línea y apretá Enter:**

   ```powershell
   irm https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.ps1 | iex
   ```

4. Cuando diga **«retomar quedó instalado»**, ya está. Cerrá PowerShell, **cerrá y volvé a abrir Claude Code**, y en un chat nuevo escribí `/retomar`.

Si te dice que falta Python o se abre la Microsoft Store, volvé al paso 1.

### Opción 3 · Mac, a mano

**¿Qué es la Terminal?** Es una app de la Mac donde se escriben comandos. Viene instalada en todas las Mac.

1. **Abrí la Terminal.** Apretá `Cmd` + `Espacio`, escribí `Terminal` y apretá Enter.
2. **Pegá esta línea y apretá Enter:**

   ```bash
   curl -fsSL https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.sh | sh
   ```

3. Si te dice que falta Python, instalalo desde [python.org/downloads](https://www.python.org/downloads/) y volvé a pegar la línea.
4. Cuando diga **«retomar quedó instalado»**, ya está. Abrí un chat nuevo en Claude Code y escribí `/retomar`.

---

## Cómo se usa

1. Abrí un chat nuevo en Claude Code y escribí **`/retomar`**.
2. Aparece la lista de tus chats, del más nuevo al más viejo. **Marcá uno o varios.**
3. ¿No está el que buscás? Escribí una palabra de su nombre en el campo de abajo y tocá el botón: te muestra solo los que coinciden.
4. Tocá **«Abrir o buscar»**. Cada chat marcado se abre en un chat nuevo, aparte, y aparece en tu lista de chats.
5. Entrá a cada uno: ya te cuenta en qué quedaron y sigue desde ahí.

También podés escribir directo **`/retomar presupuesto`** y la lista aparece ya filtrada.

> En la app de escritorio de Claude aparece la lista para marcar. En la versión de la terminal, Claude te muestra la lista en texto y le decís los números.

---

## Preguntas frecuentes

**¿Necesito cuenta de GitHub?**
No. El proyecto es público y se instala sin iniciar sesión.

**¿Mis chats se suben a algún lado?**
No. Todo pasa en tu computadora. Lo único que se conecta a internet es la actualización diaria, que baja la última versión de retomar desde acá.

**¿Se actualiza solo?**
Sí. Una vez por día, cuando usás `/retomar`, se fija si hay una versión nueva y la instala. Si la versión nueva viniera rota, no la instala y sigue con la que tenés.

**¿Funciona entre dos computadoras distintas?**
No. Lee los chats de la computadora donde lo usás.

**¿Funciona con varias cuentas de Claude en la misma computadora?**
Sí, para eso está. Si alguna vez separaste las cuentas en carpetas distintas con `CLAUDE_CONFIG_DIR`, mirá la sección técnica de abajo.

**¿Puede mandar algo sin que yo lo sepa?**
No. Todo lo que sale de tu computadora te lo muestra antes y espera tu OK en ese chat.

**Lo instalé y /retomar no aparece.**
Abrí un chat nuevo: las habilidades se cargan cuando arranca un chat. Si igual no aparece, cerrá Claude Code del todo y volvé a abrirlo.

**¿Cómo lo desinstalo?**
Borrá la carpeta `.claude/skills/retomar` de tu usuario. En Mac: `rm -rf ~/.claude/skills/retomar ~/.claude/retomar`. En Windows, desde PowerShell: `Remove-Item -Recurse -Force "$HOME\.claude\skills\retomar", "$HOME\.claude\retomar"`.

**¿Algo no funciona?**
Contalo en [Issues](https://github.com/soyalantapia/claude-retomar/issues) (con cuenta de GitHub) o avisale a quien te lo pasó.

---

## Privacidad

- Tus chats nunca salen de tu computadora.
- Los resúmenes que arma retomar quedan en la carpeta `.claude/retomar` de tu usuario. Tienen tus conversaciones, así que cuidala como cuidás tus chats. Se pueden borrar cuando quieras: se vuelven a armar solos.
- El proyecto no tiene datos de nadie: es solo el programa.

---

## Para quienes saben (técnico)

- Es una *skill* de Claude Code: `skill/retomar/SKILL.md` (las instrucciones que sigue Claude) y `skill/retomar/retomar.py` (el programa que lee los chats). Python 3.8 o más nuevo, sin dependencias. git es opcional.
- Funciona en macOS, Linux y Windows. GitHub corre las pruebas en los tres sistemas, con Python 3.8 a 3.13, y una instalación real en cada cambio y todos los lunes.
- Comandos:

  ```bash
  python3 ~/.claude/skills/retomar/retomar.py list [--page N] [--search "palabras"] [--deep]
  python3 ~/.claude/skills/retomar/retomar.py read <número | id del chat>
  python3 ~/.claude/skills/retomar/retomar.py form [--lang es|en] [--search "palabras"]
  python3 ~/.claude/skills/retomar/retomar.py update
  python3 ~/.claude/skills/retomar/retomar.py clean [--older-than DÍAS]
  ```

  En Windows usá `python` en lugar de `python3`.
- Variables: `RETOMAR_PROJECTS` (carpetas de chats, separadas por `:`, o por `;` en Windows), `RETOMAR_CACHE` (dónde guarda los resúmenes), `RETOMAR_NO_UPDATE=1` (apaga la actualización automática).
- Si cambiás tu `SKILL.md` y le sacás la línea `<!-- retomar:managed -->`, la actualización respeta tus instrucciones y solo actualiza el programa.
- Pruebas: `python3 -m unittest discover tests`. Cambios: [CHANGELOG.md](CHANGELOG.md).

---

## English

**Pick up any Claude Code chat where it stopped — even when that account ran out of usage.**

**The problem.** You are deep into a long chat, the account runs out of usage, you switch to another account or open a new chat, and Claude knows nothing. You end up pasting summaries, re-explaining decisions and hoping nothing gets done twice.

**What it does.** Type `/retomar` in any Claude Code chat, tick one or several chats, press the button, and each one opens in a new chat that already knows everything. Before answering, it reads the whole conversation, what was changed, sent or published (full text), what happened afterwards (later chats, new commits, replies), and tells you where it stopped, what is done, what is pending and the open question. Then it carries on with the same role and rules. An approval from the old chat ("send it") never counts in the new one.

**Why it works across accounts.** Claude Code stores every chat as a local file in `.claude/projects`, shared by every account on the same computer. retomar does not switch accounts or bypass usage limits.

**Install** (needs Claude Code and Python 3.8+; no GitHub account):

- Ask Claude: open a chat and say *"Install the retomar skill from https://github.com/soyalantapia/claude-retomar using its install.sh (macOS/Linux) or install.ps1 (Windows). Read the installer first and tell me what it does."*
- Windows (PowerShell): `irm https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.ps1 | iex` — when installing Python, tick "Add python.exe to PATH".
- macOS / Linux (Terminal): `curl -fsSL https://raw.githubusercontent.com/soyalantapia/claude-retomar/main/install.sh | sh`

**Updates.** Once a day it checks GitHub and installs a newer version, only if it runs; a customized `SKILL.md` is kept. `RETOMAR_NO_UPDATE=1` turns it off.

**Privacy.** Your chats never leave your computer. Briefs are stored in `.claude/retomar`; delete them any time.

## License

MIT
