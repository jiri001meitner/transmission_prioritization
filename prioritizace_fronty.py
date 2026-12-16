"""Rozhodování o prioritách souborů torrentů a výpis stavu (bez spojení s Transmission).

Pracuje nad slovníkem `torrents_info` {id torrentu: údaje}, který sestaví
`transmission_prioritizace.py`; soubory mají klíč `fronta` se stavem
`nezpracovano`, `snizit`, `preskoceno_snizit` nebo `zvysit`.
"""

from typing import Any

TorrentyInfo = dict[int, dict[str, Any]]


def vypsat_torrent_info(torrents_info: TorrentyInfo) -> None:
    """Vypíše informace o všech torrentech."""
    for tr_id, info in torrents_info.items():
        print(f"Torrent ID: {tr_id}")
        for key, value in info.items():
            if key != "soubory":
                print(f"  {key}: {value}")
        print("  Soubory:")
        for fname, file_info in info["soubory"].items():
            print(f"    {fname}:")
            for file_key, file_value in file_info.items():
                print(f"      {file_key}: {file_value}")
        print()


def stav_snizeni(info: dict[str, Any], file_info: dict[str, Any], unwanted: list[str]) -> str:
    """Fronta souboru podle pravidel pro snížení priority."""
    if file_info["priority"] == "low":
        print(f"Přeskakuji soubor s nízkou prioritou: {file_info['name']}")
        return "preskoceno_snizit"
    if (
        not file_info["selected"]
        or any(file_info["name"].endswith(ext) for ext in unwanted)
        or info["status"] != "downloading"
        or file_info["completed"] == file_info["size"]
    ):
        return "snizit"
    return "preskoceno_snizit"


def logika_snizeni_priority(torrents_info: TorrentyInfo, unwanted: list[str]) -> None:
    """Označí soubory ke snížení priority, ostatní jako přeskočené."""
    for info in torrents_info.values():
        if info["bandwidthPriority"] == -1:
            for file_info in info["soubory"].values():
                file_info["fronta"] = "preskoceno_snizit"
            continue
        for file_info in info["soubory"].values():
            if file_info["fronta"] == "nezpracovano":
                file_info["fronta"] = stav_snizeni(info, file_info, unwanted)


def logika_zvyseni_priority(torrents_info: TorrentyInfo) -> None:
    """V každém nedokončeném torrentu označí ke zvýšení nejvíc stažený soubor."""
    for info in torrents_info.values():
        if info["progress"] == 100.0:
            continue
        soubory_ke_zpracovani = [
            file
            for file in info["soubory"].values()
            if file["fronta"] == "preskoceno_snizit" and file["completed"] / file["size"] < 1
        ]
        if soubory_ke_zpracovani:
            nejvetsi = max(soubory_ke_zpracovani, key=lambda file: file["completed"] / file["size"])
            nejvetsi["fronta"] = "zvysit"


def fronta(torrents_info: TorrentyInfo, stav: str) -> list[tuple[int, str]]:
    """Dvojice (id torrentu, jméno souboru) se zadaným stavem fronty."""
    return [
        (tr_id, file_info["name"])
        for tr_id, info in torrents_info.items()
        for file_info in info["soubory"].values()
        if file_info["fronta"] == stav
    ]
