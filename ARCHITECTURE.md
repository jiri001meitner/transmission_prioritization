# Architektura transmission_prioritization

Sada samostatných skriptů nad vzdálenou správou Transmission (RPC na
localhostu, knihovna `transmissionrpc`). Instalace v [README.md](README.md).

## Části

| Soubor | Co dělá |
| --- | --- |
| `transmission_prioritizace.py`, `transmission_prioritizace_simple.py` | nastaví priority a nežádoucí soubory torrentů |
| `prioritizace_fronty.py` | rozhodování o frontách priorit a výpis stavu pro `transmission_prioritizace.py` (bez spojení s Transmission) |
| `transmission_prioritizace` | spouštěč: zajistí běžící `transmission-qt`, uklidí `.torrent` v `~/Downloads`, spustí prioritizaci |
| `transmission_add_magnet.py`, `magnet` | přidání magnet odkazu |
| `transmission_blocklist.py` | správa blocklistu |
| `install.sh` | instalace závislostí a vytvoření přihlašovacích údajů |

## Tok dat a stav

Skript → RPC Transmission na localhostu (jméno a heslo) → změna priorit
torrentů. Konfigurace je mimo repozitář:
`~/.config/transmission/pass.json` (přihlašovací údaje, jen lokálně)
a `~/.config/transmission/unwanted.json` (přípony nežádoucích souborů).

## Bezpečnostní hranice

- RPC je jen na localhostu; přihlašovací údaje nejsou v repozitáři.
- Hlášení zranitelností: [SECURITY.md](SECURITY.md).
