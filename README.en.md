<div align="center">

<img src="src/traductor_es/ui/icono.png" alt="" width="96">

# ModpackES

**Translate Minecraft modpacks into Spanish:** quests, guidebooks, KubeJS scripts, and the text of every
mod, in a couple of clicks.

*(The app's interface and the commands shown below are in Spanish — see [FAQ](#faq) for why.)*

[![CI](https://github.com/Consterna/ModpackES/actions/workflows/ci.yml/badge.svg)](https://github.com/Consterna/ModpackES/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/Consterna/ModpackES?label=version)](https://github.com/Consterna/ModpackES/releases/latest)
[![GPL-3.0 license](https://img.shields.io/badge/license-GPL--3.0-blue)](LICENSE)
![Windows 10 & 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D6)
![Minecraft 1.7.10 to 26.x](https://img.shields.io/badge/Minecraft-1.7.10%20to%2026.x-62B47A)

[Español](README.md) · **English** · [中文](README.zh-CN.md)

[**Download the installer**](https://github.com/Consterna/ModpackES/releases/latest/download/ModpackES-instalador.exe)
· [portable version](https://github.com/Consterna/ModpackES/releases/latest/download/ModpackES-portable.zip)
· [How to use it](#how-to-use-it) · [FAQ](#faq) · [Changelog](CHANGELOG.md)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/captura-claro.png">
  <img src="docs/captura.png" alt="ModpackES window with an analyzed modpack: instance cards on the left; on the right, the steps, the number of mods, books, quests and scripts, and the «Translate 295 texts · US$ 0.01» button" width="820">
</picture>

</div>

## What it does

ModpackES reads your modpack, finds everything that's still in English, and translates it with Google's
Gemini or any OpenAI-compatible engine, including models that run for free on your own PC (LM Studio,
Ollama). It works with **any version** (1.7.10 to 26.x), **any loader** (Forge, NeoForge, Fabric, Quilt)
and **any launcher**, and writes all seven Spanish variants of the game at once.

- **It doesn't modify mod jars.** Everything that comes from mods goes into a separate resource pack.
- **Everything is backed up.** One button restores the modpack's original text.
- **You never pay twice.** Whatever is already translated stays in a memory that gets reused, even across
  modpacks (from another modpack, only the parts that came out without doubts).
- **It respects formatting.** Colors, links, variables and commands come through untouched; whatever
  doesn't pass the quality rules is retried or left in English rather than breaking something.

| Content | Formats | Where it goes |
|---|---|---|
| Mod text (items, blocks, menus, tooltips) | `lang/*.json` (1.13+) and `.lang` (1.12 and earlier), including nested jars (also the ones Fabric and Quilt declare outside `META-INF/jars`), KubeJS, and the modpack's own resource packs | `Traduccion_ES` resource pack |
| Quests | FTB Quests (text inside chapters, the `lang/` folder from 1.21+ and its JSON5 version from 26.x, 1.12's NBT, and the name of reward items, also in 1.12; never the items a task asks for, since FTB Quests compares those), BetterQuesting, HQM, Heracles | In place, with a backup |
| Guidebooks | Patchouli (also the fields a mod's own templates show, such as Blood Magic's `heading`), Mantle (Tinkers), Citadel (Alex's Mobs), GuideME (AE2), Lavender. Modonomicon works through language keys | Resource pack (or in place, if it's a book that belongs to the modpack itself) |
| KubeJS scripts | What the player sees: `tell`, `notify`, `displayName`, `Text.of`, tooltips, JEI/REI/EMI info, REI group names, messages built from pieces before a `tell`, and the text of `tellraw`, `title` and `say` inside `runCommand` | In place, with a backup |
| CraftTweaker scripts | The visible parts of the `.zs` files in `scripts/`: `addTooltip`, `addShiftTooltip`, `displayName`, `setDisplayName`, JEI descriptions (`addDescription`, `addInfo`) and the text of `game.setLocalization` | In place, with a backup |
| Datapacks and tips | Functions (`.mcfunction`: `tellraw`, `title`, `say`), advancement titles and descriptions, loading-screen tips (the Tips mod), and the names, descriptions and written books of the items loot tables hand out. They're found by their structure (`data/<namespace>/functions/…`), whether they're in `kubejs/data`, `global_packs`, `datapacks`, `config/openloader`, or inside a world's own datapacks, loose or inside a `.zip`. Text components work in JSON (up to 1.21.4) and in SNBT (from 1.21.5 on) | In place, with a backup |
| Main menu (FancyMenu and Drippy) | Button text (`label`, `hoverlabel`, `description`) and the text/splash entries set to `source_mode = direct`, in both the v3 and v2 layouts under `config/fancymenu/customization/`. FancyMenu's own placeholders, the `%#…%` colors and the `%n%` line break are left untouched; anything already using a language key is skipped | In place, with a backup |
| Shader options | The shaderpack options menu (`shaders/lang/en_US.lang`) with Iris or Oculus, which give priority to the game's own language. A key that two shaderpacks use with different text is left untranslated, and any Spanish a shaderpack already ships with is copied over | `Traduccion_ES` resource pack (the shaderpack itself is never touched) |
| Mod descriptions | Each mod's description in the mods list, using the keys read by Mod Menu (Fabric and Quilt) and by NeoForge from 1.20.4 on. Forge has no key for this | `Traduccion_ES` resource pack |
| Loader text | NeoForge's or Forge's own menus, commands and common tag names, plus FancyModLoader's messages, whose jars live in the launcher's `libraries/` folder. Any Spanish they already ship with is copied, and the rest gets translated | `Traduccion_ES` resource pack |
| Origins mod | The name and description of origins, powers and layers (`data/<namespace>/origins`, `powers`, `origin_layers`), in jars and datapacks, using the key each version relies on: the literal text up to Origins 1.10 and in the Forge port, and `origin.<namespace>.<path>.name` from 1.13 on. In 1.11 and 1.12 origins are hardcoded text and stay as-is | `Traduccion_ES` resource pack (the data itself is never touched) |
| Other menus | CustomMainMenu (1.12: buttons, labels and splash text in `config/CustomMainMenu/*.json`) and BisectHost Menu's server announcement (`config/bhmenu-client.toml`) | In place, with a backup |
| Text hardcoded in a mod's code | Chat messages, action-bar text, tooltips and button text that a mod has written directly into its Java code. A resource pack can't reach those: the app translates them into a lookup table read by the **ModpackES Runtime** support mod (client-only, Forge 1.12.2, 1.16.5, 1.17.1, 1.18.2, 1.19.2 and 1.20.1, NeoForge 1.20.1, 1.21 through 1.21.11 and 26.1 through 26.3, and Fabric 1.19.4, 1.20 through 1.20.6, 1.21 through 1.21.11 and 26.1 through 26.3) | Table inside the resource pack; the mod is only installed if you ask for it |

Whatever a mod already ships in Spanish is left alone, and if one variant exists (for example `es_es`), it's
copied to the others at no cost. Older Patchouli books that keep their text baked into the jar can't be
translated without modifying the mod: the app tells you which ones those are.

The Spanish variant you pick (Latin American by default) goes to every Spanish-language file the game reads.
With **"Also translate a separate version for Spain"** (`--tambien-es-es`), `es_es` gets its own translation,
using the names the game uses in Spain ("Roca", "objeto"…). It costs another translation the first time;
after that it comes out of memory for free. This only applies to things that have one file per language
(mods, books, and FTB Quests' `lang/` folder). Scripts and quests written directly inside chapters only have
a single language and stay in whichever Spanish variant you chose.

## How to use it

1. Download and install
   [`ModpackES-instalador.exe`](https://github.com/Consterna/ModpackES/releases/latest/download/ModpackES-instalador.exe):
   it installs just for your user, with no admin rights needed, and starts up faster. If you'd rather not
   install anything, download the portable version
   [`ModpackES-portable.zip`](https://github.com/Consterna/ModpackES/releases/latest/download/ModpackES-portable.zip),
   extract the whole zip and open `ModpackES/ModpackES.exe`. It ships inside a folder, not as a loose `.exe`,
   for safety: a program opened straight from Downloads could load files another program left lying around
   there.
2. Close Minecraft and open ModpackES.
3. Pick the instance from the sidebar on the left: each card shows the Minecraft version, the loader, and
   whether it's already translated. Instances from Prism Launcher, MultiMC, CurseForge, Modrinth,
   ATLauncher, GDLauncher and the official launcher show up automatically, from their usual folder. If
   yours doesn't appear (for example, because you moved the instances folder in the launcher's settings),
   drag its folder onto the window or use "Choose folder…".
4. Pick an engine using the tab in the top right (see [Engines](#engines)). With Gemini, click "Save
   key…" and paste your key from [aistudio.google.com/apikey](https://aistudio.google.com/apikey); it's
   stored in the Windows Credential Manager, never in a file. With LM Studio or Ollama you don't need a
   key at all: start its server and click "Test connection" to pick the model.
5. Click **Analyze (free)**. The cards for mods, books, quests and scripts show how many texts are
   missing, and the button shows how much it would cost. Uncheck anything you don't want translated.
6. Click **Translate**. When it's done it activates the pack and switches the game to Spanish (you can
   change that under "Advanced options").

If it's interrupted or you cancel it, just analyze again and translate again: it picks up where it left
off. The steps above (Engine, Analyze, Translate, Done) show which one you're on, and Ctrl+Enter presses
the main button.

The gear icon at the top switches the theme (following Windows, dark, or light) and the new-version
notice.

The optional **Setting** field tells the engine what the modpack is about: "cozy farming, friendly tone;
'Bells' is the village currency." It helps with tone and with terms specific to the pack, and it's saved
per instance.

**Quality** (under "Advanced options" and `--calidad`):
- **Balanced**, the default profile: anything that came out with doubts gets fixed once. The fix only
  sticks if a blind judge prefers it. Costs around 5% more.
- **Maximum:** on top of that, every short text gets translated three times and the result is chosen by
  consensus, and quests and books are reviewed too. Costs 30% more, plus the review. With Gemini 3.8
  Flash it didn't measurably improve anything: it's an option for models that are shakier.
- **Economic:** only the automatic fixes.

**Automatic review** (optional, under "Advanced options", quests and books only): after translating,
another request to the engine judges every new translation [GEMBA-MQM](https://aclanthology.org/2023.wmt-1.64)-style
(accuracy, terminology, fluency and style, with minor, major or critical severity), and anything marked
critical gets translated again with the error pointed out. The new translation has to pass the same rules
and beat the previous one in front of a blind judge, in both orders; otherwise the previous one stays.
Your own manual corrections are never reviewed. This adds to the cost of those texts (the analysis already
accounts for it), and its marks aren't infallible: they're there to decide what to redo, not as a quality
grade.

**Text hardcoded in mod code** (optional): turn on "Include text hardcoded in mod code" under "Advanced
options" and click **More ▸ Install the support mod**. The app translates the phrases it finds in mods'
code, and the support mod displays them in Spanish in chat, the action bar and tooltips. It only changes a
text if it's **identical** to the one in the table (there's no live or online translation), recognizes
phrases with `%s`/`%d` placeholders as templates, also changes the button text of a screen when it opens
and, on Forge and NeoForge, tooltips that don't belong to items; text a screen draws directly can't be
changed without Mixin and is left alone. For now it exists for Forge 1.12.2, 1.16.5, 1.17.1, 1.18.2,
1.19.2 and 1.20.1, NeoForge 1.20.1, 1.21 through 1.21.11 and 26.1 through 26.3, and Fabric 1.19.4, 1.20
through 1.20.6, 1.21 through 1.21.11 and 26.1 through 26.3. Quilt loads Fabric mods through Quilted Fabric
API (up to 1.21.1) and hasn't been tested on Quilt itself. It can't exist for Fabric 1.16.5, 1.18.2 or
1.19.2: Fabric API has no client chat event in those versions, and the app says so. **More ▸ Remove the
support mod** takes it out of the mods folder; from the command line: `modpackes instalar-runtime PATH
[--quitar]`, and `--java` on `analizar`/`traducir`. To check it in-game, with the mod installed and the
game in Spanish, type `/tellraw @s "TPA request expired!"` (or any phrase from the table).

**Exhaustive script mode** (optional, under "Advanced options" or with `--exhaustivo`): also translates
KubeJS script phrases whose use isn't understood (for example, text passed through a function the pack
defines itself). This can touch script logic, which is why it's off by default; everything is still backed
up and can be restored with "Restore the original."

**More ▸ What's still in English** (or `modpackes cobertura PATH [--java]`) lists what doesn't get
translated and why, without changing anything: script phrases whose use isn't understood, phrases inside
other mods' commands (e.g. `emberstextapi queue`), whose format the app doesn't recognize and so leaves
alone, and text hardcoded in mods' code, which a resource pack can't reach. The analysis step already
warns about script phrases.

**What changed since the last translation:** when a new version of the modpack comes out, just click
"Analyze" again. Below the cost you'll see a line like "Since the last translation (2026-11-12): 40 new, 3
changed, 5 deleted." The detail, per mod and per quest/book/script file, comes from `modpackes cambios
PATH`, which writes nothing. There you'll see the new keys, the changed ones, the deleted ones, and what it
would cost to translate just that difference. Applying it is as simple as clicking "Translate": whatever's
already in memory isn't paid for again. To compare, every translation stores a short hash of each English
text (never the text itself) in the pack's marker file (`resourcepacks/Traduccion_ES/traductor_es.json`).
If the pack was translated with an older version of the app that doesn't have that index, anything not in
memory is counted as new.

**More ▸ Restore the original** returns quests, scripts and the modpack's own books to the modpack's text.
A file that changed after being translated (because you updated the modpack or edited it by hand) is never
overwritten: it's left as-is, and the notice names it. To remove mod translations, just disable the
resource pack.

**More ▸ Corrections…** searches any text in memory (in English or in Spanish) and lets you fix its
translation by hand. A correction overrides everything else, applies to every quest, book and mod where
that text shows up, and takes effect the next time you translate, for free. If a correction is missing one
of the original's codes (`%s`, `§a`, `$(l)`…), it isn't saved, so it can't break the game.

> [!NOTE]
> The executable has no digital signature yet ([code signing policy](#code-signing-policy)), so Windows
> SmartScreen may warn you the first time. Click
> "More info" → "Run anyway". You can verify the file with the SHA-256 included on each release page, or
> with `gh attestation verify ModpackES-instalador.exe -R Consterna/ModpackES` (or
> `ModpackES-portable.zip`), which confirms this repository's GitHub Actions built it.

## Engines

| Engine | Key | Cost | Notes |
|---|---|---|---|
| **Gemini** (default) | Yes, from Google AI Studio | What "Analyze" estimates; half that with "Cheaper, but slower" | The most tested: Farming Crossing 4 was translated with it |
| **OpenRouter** | Yes | Depends on the model you pick | Gives access to many models with a single account |
| **DeepSeek** | Yes | Per its price list | Replies in plain JSON; the validator checks every text the same way |
| **LM Studio** / **Ollama** | No | Free | The model runs on your own PC, no internet needed. Quality depends on the model and your hardware |
| **Any other OpenAI-compatible server** | Optional | Depends on the server | Any server exposing `/v1/chat/completions` |

Every engine gets the same instructions and goes through the same quality rules: anything that loses a
code or comes back in English is discarded. With small local models (under roughly 7 billion parameters)
it's more likely that the JSON format breaks and more text is left in English; LM Studio's own
documentation warns about the same thing.

**Recommended local model: Gemma 4 E2B** (Google's QAT Q4_0 build, Apache 2.0 license). In a measurement
with 400 real mod texts, CPU only, it translated 397 of them, with a chrF of 73.7. It used 3.7 GB of RAM
and took about 8 minutes. Gemma 4 E4B scored one point higher (a difference that doesn't stand out from
noise), but takes twice as long and needs almost 6 GB; Qwen3.5 4B landed clearly below both. If you use
`llama-server`, start it with `--reasoning off`: without that, Gemma "thinks" before every reply and runs
about 14 times slower. Details in [docs/calidad.md](docs/calidad.md).

## Cost

With `gemini-3.8-flash`, a large modpack (around 800,000 characters to translate) costs roughly **US$2 to
2.5**, and half that with the "Cheaper, but slower" option (Batch API), which can take anywhere from
minutes to hours. A small modpack costs a few cents. These are estimates based on Google's November 2026
pricing: starting January 1, 2027 Google doubles the price of gemini-3.8-flash, and the app already
accounts for that. The "Analyze" button calculates your modpack's cost before spending anything, as a
range (the exact figure depends on how much the model reasons).

Gemini's free tier is fine for trying it out, but it has per-minute and per-day request limits that a
large modpack blows through right away. With billing enabled (tier 1), it translates in one go.

> [!IMPORTANT]
> Gemini's API terms require you to be **18 or older**. If you're younger, use a local engine (LM Studio or
> Ollama), which never sends anything outside your PC.

## Multiplayer

Quests and server-side scripts are read by the server. "More ▸ Server kit…" builds a `.zip` with those
files already translated, the resource pack for players, and instructions. "Export pack…" produces just
the resource pack, ready to publish: with `pack.png`, a `LEEME.txt` (readme noting it's a machine
translation, whether a person reviewed it, which engines were used, and credits), the modpack's version in
the file name, and `supported_formats` in `pack.mcmeta` for versions that use it (1.20.2 through 1.21.8).

> [!WARNING]
> Before **publishing** the pack or the kit, check the license of the modpack and its mods: a translation
> counts as a derivative work, and many licenses (all-rights-reserved, CC-BY-ND) don't allow publishing one
> without the author's permission. Platforms have their own rules too: Modrinth, for instance, doesn't
> allow projects made mostly with AI and requires AI-generated content to be flagged. The safe approach is
> to review the translation by hand and ask for permission. Using it yourself, or on your own server, needs
> no publishing at all.

## Sharing a translation

One person translates and pays; everyone else applies it for free.

- **"More ▸ Export translation package…"** saves a `.modpackes.zip` with the part of your memory that
  modpack uses, your corrections to those texts, your glossary, and the pack's info (name, version,
  Minecraft version, dialect, models used, and whether it was reviewed). If you also translated the Spain
  variant, it's included separately. It carries nothing from the mods or the modpack itself.
- **"More ▸ Import translation…"** applies a `.modpackes.zip` without calling any engine: it saves it to
  your memory and writes the translation. Your own corrections and glossary terms are never overwritten.
  If the package is from a different version of the modpack, it warns you: whatever changed stays in
  English until you translate it. If it includes the Spain variant, `es_es` gets it even if you didn't
  check that option.
- It can also import a **Spanish resource pack** (`.zip` or folder), even one that isn't active in-game,
  including its Patchouli books: its text gets matched up with your mods' English and goes into memory the
  same way.

The modpack's name and version are read from BetterCompatibilityChecker (`config/bcc-common.json`,
`bcc.json` or `bcc-common.toml`), from Prism, from CurseForge, or from `modrinth.index.json`; if none of
those exist, the folder name is used instead.

## FAQ

<details>
<summary><b>Can it break my modpack?</b></summary>

Every file that gets changed is backed up first in `traductor_es/respaldo` inside the instance, and
"More ▸ Restore the original" brings them back. A backup is never overwritten: if the modpack was updated,
the old one moves to `traductor_es/anteriores/`, one folder per update; once a translation finishes, the
ones no longer needed are deleted, always keeping the last 3 and anything under 90 days old. The backup
log has a duplicate (`registro.copia.json`) in case it gets corrupted. Files are rewritten losslessly (only
the translated texts change), and the tests validate the result with the game's actual parsers (Gson and
FTB Library's SNBT).
</details>

<details>
<summary><b>What happens when the modpack updates?</b></summary>

Analyze and translate again. Whatever was already translated comes out of memory for free, and only the
new part is paid for.
</details>

<details>
<summary><b>What gets sent, and to whom?</b></summary>

Only the texts that need translating, with their codes swapped for placeholders, the mod's key as context,
and the setting description if you wrote one. They go only to the engine you picked; with LM Studio or
Ollama nothing leaves your PC. Nothing else is sent. On startup, the app checks GitHub for a new version
(without sending any of your data); this can be turned off in the gear menu, under "Notify me of new
versions on startup".

Keep in mind that, under Google's terms, data from Gemini's free tier may be used to improve their
products, with human review; with billing enabled, it isn't. In the European Economic Area, Switzerland
and the UK, the paid-tier terms always apply. The texts being sent belong to the mod authors: check the
terms of whichever provider you use.
</details>

<details>
<summary><b>Why did a text stay in English?</b></summary>

Because the translation didn't pass the quality rules (it lost a code, changed what a command does, or was
still in English) even after retries. That's better than putting in text that breaks the game. You can
translate again later: only what's still pending gets retried.
</details>

<details>
<summary><b>Does it work on Linux or macOS?</b></summary>

The `.exe` is for Windows. The code is Python and almost all of it is cross-platform, but launcher
detection and key storage have only been tested on Windows.
</details>

## Command line

From the source code (see [Development](#development)):

```
uv run modpackes instancias
uv run modpackes analizar "INSTANCE PATH"
uv run modpackes cambios "PATH" [--json]   # what changed since the last translation, and the cost (read-only)
uv run modpackes traducir "PATH" [--dialecto es_es | --tambien-es-es] [--solo misiones,libros] [--lotes] [--modelo gemini-3.5-flash-lite] [--contexto "cozy farming"] [--revisar] [--calidad economico|equilibrado|maximo]
uv run modpackes restaurar "PATH"
uv run modpackes cobertura "PATH" [--java]   # what's still in English and why (read-only)
uv run modpackes glosario listar | agregar "Death Knights" "Caballeros de la Muerte" | quitar "Fluix" | importar terminos.json
uv run modpackes exportar "PATH" [FILE.zip] [--revisado] [--kit]   # a pack ready to publish (or a server kit)
uv run modpackes paquete exportar "PATH" [FILE.modpackes.zip] [--revisado] [--dialecto es_es]
uv run modpackes paquete importar "PATH" FILE.modpackes.zip|PACK.zip|FOLDER [--no-activar]   # no API needed
uv run modpackes clave guardar [--motor openrouter]
uv run modpackes modelos [--motor ollama]
```

> The command and flag names themselves are in Spanish — they're the app's real interface, not translated
> placeholders.

With another engine: `--motor openrouter|deepseek|lmstudio|ollama|personalizado`, `--modelo NAME` and, for
the custom one, `--direccion http://server/v1`. The key can also be passed as an environment variable:
`GEMINI_API_KEY` or `MODPACKES_CLAVE_<ENGINE>` (for example `MODPACKES_CLAVE_OPENROUTER`).

The **user glossary** (`glosario`) holds the terms you want translated the same way every time, including
names that shouldn't be translated at all (`"Fluix": "Fluix"`). They override everything else, and if a
translation doesn't use them, that text gets retried with a warning. They're stored in `glosario.json`
inside the app's data folder and apply to every modpack you translate.

`traducir --simular` runs a full dry run with no API calls (it just prefixes each text with "ES"); use it
on a copy. It saves nothing to the translation memory, so the next real translation doesn't reuse those
texts.

## How it protects your modpack

- Formatting codes (`%s`, `§a`, `&c`, `$(l)`, `{image:…}`, `${…}`, commands, ids, links) are swapped for
  placeholders before the text is sent out. A translation that loses or invents a placeholder is discarded.
- Every translation passes quality rules: it can't be empty, still be in English, have a suspicious length,
  or introduce new line breaks. Whatever fails is retried, and if it's still wrong, it's left in English.
- Files are rewritten losslessly: only the translated texts change, and everything else stays byte-for-byte
  identical.
- A glossary with the official Minecraft and mod names keeps the same terms consistent across quests, books
  and scripts. Terms that repeat in a modpack's own names are translated first and locked in, and the
  engine is told where each text comes from.
- Checks that don't depend on the model: proper nouns from the glossary keep their capitalization ("the
  Quantum Ring"), names that shouldn't be translated ("Creeper", a boss's name) are protected, and a name
  that repeats a word ("Improved Health Improvement") gets retried, asking the model to fix only what
  failed.
- Against a 148-text reference bank, Gemini 3.8 Flash translated 100% of it with a chrF of 85 and
  respected every glossary term: details and limits of that measurement are in
  [docs/calidad.md](docs/calidad.md).

## Privacy

The app has no accounts and sends no statistics. It only connects to the translation engine you choose, when
you translate, and to GitHub, to check for new versions (you can turn that off in **Ajustes**). What goes to each
and what stays on your PC: [docs/privacidad.md](docs/privacidad.md#privacy-english).

## Code signing policy

Until SignPath approves the project, releases ship unsigned. Once they are signed:

Free code signing provided by [SignPath.io](https://signpath.io), certificate by
[SignPath Foundation](https://signpath.org).

- Only the installer and the `.exe` built by GitHub Actions from this repository, with the
  [release workflow](.github/workflows/release.yml), get signed.
- Authors and reviewers: [Cristian (Consterna)](https://github.com/Consterna), the project's only maintainer.
  Changes from anyone else go through a pull request he reviews.
- Approver for every signing request: [Cristian (Consterna)](https://github.com/Consterna).
- Privacy: [docs/privacidad.md](docs/privacidad.md#privacy-english).

## Development

Requirements: [uv](https://docs.astral.sh/uv/) (installs Python 3.13 on its own) and, for the tests that
use the game's own parsers, a JDK 17 or newer (the one bundled with Prism Launcher works fine).

```
uv sync
uv run python scripts/verificar.py            # ruff, strict pyright, compileall and pytest with coverage
uv run python scripts/verificar.py --rapido   # without the Java tests or the real-world corpus
uv run python scripts/construir_exe.py        # dist/ModpackES-portable.zip (the program's folder)
uv run python scripts/construir_exe.py --instalador  # dist/ModpackES-instalador.exe (needs Inno Setup 6.7+)
uv run python scripts/probar_exe.py           # extracts the zip, launches the .exe and analyzes a test modpack
uv run python scripts/probar_exe.py --instalador  # installs into a temp folder, tests it, then uninstalls
```

The app's data (memory, glossary, preferences and `registro.log`) lives in `%LOCALAPPDATA%\traductor-es`;
the `TRADUCTOR_ES_DATOS` variable moves it elsewhere. The Java tests look for Gson in Prism Launcher's
libraries, or use whatever jar `TRADUCTOR_ES_GSON` points to (which is how they run in CI). Read
[CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md) before sending changes.

## Credits

Ideas drawn from [MinecraftModsLocalizer](https://github.com/Y-RyuZU/MinecraftModsLocalizer) (MIT),
[MineAI Modpack Translator](https://github.com/Thedrezik/MineAI-Modpack-Translator) (MIT),
[mc-questing-mod-localizer](https://github.com/peunsu/mc-questing-mod-localizer) (MIT),
[mc_translator](https://github.com/chrysoljq/mc_translator) (GPL-3.0, the modpack-setting idea) and
[AutoTranslation](https://github.com/yuefdev/minecraft-ai-translator) (AGPL, ideas only: user corrections
and local models). The automatic review follows the GEMBA-MQM method (Kocmi and Federmann, WMT 2023). No
code was copied from any of them. Each mod's format was verified against its own source code (FTB Quests,
BetterQuesting, HQM, Heracles, Patchouli, Mantle, GuideME, Lavender). The libraries the app uses are listed
in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## License

© 2026 Cristian. ModpackES is free software under the
[GNU General Public License v3.0 or later](LICENSE): you can use it, study it, modify it and share it, as
long as any version you distribute stays free, with its source code and this same license.

ModpackES is not affiliated with Mojang Studios, Microsoft, or Google. Minecraft is a trademark of Mojang
Studios.

---

*This is a translation of the project's [Spanish README](README.md), kept up to date on a best-effort
basis. The Spanish version is authoritative if the two ever disagree.*
