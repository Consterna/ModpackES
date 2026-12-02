[Español](SECURITY.md) · **English** · [中文](SECURITY.zh-CN.md)

# Security

## Supported versions

Only the latest published version receives fixes.

## Reporting a vulnerability

Don't open a public issue. Use GitHub's private form:
[Report a vulnerability](https://github.com/Consterna/ModpackES/security/advisories/new).

Describe what happens, how to reproduce it, and which version you're using. You'll get a reply as soon as
possible, and once it's fixed, the report is published with credit to whoever found it (if they want that).

## How ModpackES handles your data

- Engine keys (Gemini or another provider) are stored in the Windows Credential Manager, one per engine;
  never in a file or in the app's own settings.
- The text to be translated is sent only to the engine you pick (Gemini, another provider, or a server
  running on your own PC).
- On startup, the app asks GitHub's public API for the latest version, without sending any of your data;
  this can be turned off. It never downloads or installs anything on its own.
- Everything else (translation memory, glossary, preferences, and `registro.log`) stays in
  `%LOCALAPPDATA%\traductor-es`. The log masks the key and any text that looks like an API key, and
  "Copy diagnostics" also replaces your personal folder with `~`.

---

*This is a translation of the project's [Spanish security policy](SECURITY.md), kept up to date on a
best-effort basis. The Spanish version is authoritative if the two ever disagree.*
