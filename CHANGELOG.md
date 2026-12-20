# Changelog

## 1.2.0 — 2026-12-20
- One-command install for macOS, Linux (`install.sh`) and Windows (`install.ps1`).
- Self-update from GitHub once a day; never installs a file that does not run; keeps a customized `SKILL.md`.
- Form to tick several chats: each one opens in a new session, in parallel, never in the current chat.
- Clickable list with live search, for apps that render widgets.
- Briefs show what outgoing actions returned, marked as data, never as instructions.
- Search ignores accents and case; huge first messages, colliding ids, broken or half-written chats, unwritable cache and bad arguments are handled.
- Tests run on macOS, Linux and Windows with Python 3.8 and 3.12.

## 1.0.0 — 2026-12-20
- First version: list chats, build a full brief of one and pick it up from another account.
