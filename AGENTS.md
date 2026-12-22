# AGENTS.md

Hlavní a jediný závazný zdroj pravidel pro AI agenty a vývojáře v repozitáři
**transmission_prioritization** (skripty pro priority stahování v Transmission
přes transmissionrpc).

Soubory `CLAUDE.md`, `COPILOT.md` a `GEMINI.md` jsou pouze symlinky na tento
soubor. `README.md`, `ARCHITECTURE.md`, `SECURITY.md`, `knowledge/` a
`skills/` jsou doplňková dokumentace; při rozporu platí tento soubor.

**Než začneš pracovat, projdi `skills/INDEX.md`** a odpovídá-li zadání
některému skillu, načti jeho `SKILL.md` dřív, než začneš měnit soubory.

## 1. Komunikace

- Česky, stručně, technicky přesně. Nejistotu výslovně označ, nehádej.

## 2. Ověřování a kontroly

- Změnu skriptu ověř proti běžícímu Transmission s povolenou vzdálenou správou
  na localhostu.
- Lokálně `scripts/check.sh` (shellcheck, ruff, pylint, limit délky změněných
  souborů); `.githooks/pre-commit` zapni v každém klonu:
  `git config core.hooksPath .githooks`.
- Změna jen dokumentace: kontrola obsahu, odkazů a diffu.
- Co ověřit nešlo, uveď i s důvodem. Varování se opravují, nepotlačují.
- Bash: `#!/usr/bin/env bash`, `set -Eeuo pipefail`, shellcheck čistý.

## 3. Tajemství

- Hesla, tokeny a klíče do repozitáře nepatří a nevypisují se do výstupu.
- Zranitelnosti se hlásí neveřejně podle `SECURITY.md`.

## 4. Dokumentace

- Změna chování nebo instalace → `README.md`; změna struktury nebo
  bezpečnostní hranice → `ARCHITECTURE.md`.
- Netriviální fakt → `knowledge/` (jeden fakt = jeden soubor + řádek
  v `knowledge/INDEX.md`). Opakovaný postup → `skills/<nazev>/SKILL.md`.
