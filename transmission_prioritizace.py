#!/usr/bin/env python3
"""
Modul pro správu a výpis informací o torrentech získaných z Transmission.
"""

import json
import os
import threading

import transmissionrpc

from prioritizace_fronty import (
    fronta,
    logika_snizeni_priority,
    logika_zvyseni_priority,
    vypsat_torrent_info,
)

# Načtení přihlašovacích údajů
with open(os.path.expanduser("~/.config/transmission/pass.json"),
          "r", encoding="utf-8") as file:
    credentials = json.load(file)

username = credentials["username"]
password = credentials["password"]

# Načtení nechtěných přípon souborů
with open(os.path.expanduser("~/.config/transmission/unwanted.json"),
          "r", encoding="utf-8") as file:
    unwanted = json.load(file)["unwanted"]

# Připojení k Transmission RPC
client = transmissionrpc.Client('localhost', port=9091,
                                user=username, password=password)

torrents_info = {}

# Načtení a zpracování torrentů
torrenty = client.get_torrents()
if torrenty:
    for torrent in torrenty:
        soubory_info = [
            {
                "name": file['name'],
                "size": file['size'],
                "completed": file['completed'],
                "priority": file['priority'],
                "selected": file['selected'],
                "fronta": "nezpracovano",
                "zpracovano": False
            }
            for file in torrent.files().values()
        ]
        data_torrentu = {
            "jmeno_torrentu": torrent.name,
            "hash_torrentu": torrent.hashString,
            "error": torrent.error,
            "errorString": torrent.errorString,
            "comment": torrent.comment,
            "creator": torrent.creator,
            "activityDate": torrent.activityDate,
            "bandwidthPriority": torrent.bandwidthPriority,
            "magnetLink": torrent.magnetLink,
            "downloadDir": torrent.downloadDir,
            "status": torrent.status,
            "isFinished": torrent.isFinished,
            "isPrivate": torrent.isPrivate,
            "isStalled": torrent.isStalled,
            "progress": torrent.progress,
            "download_rate": torrent.rateDownload,
            "downloadLimit": torrent.downloadLimit,
            "honorsSessionLimits": torrent.honorsSessionLimits,
            "upload_rate": torrent.rateUpload,
            "peers_connected": torrent.peersConnected,
            "queue_position": torrent.queuePosition,
            "total_size": torrent.totalSize,
            "uploaded": torrent.uploadedEver,
            "downloaded": torrent.downloadedEver,
            "addedDate": torrent.addedDate,
            "startDate": torrent.startDate,
            "doneDate": torrent.doneDate,
            "peer_limit": torrent.peer_limit,
            "peersConnected": torrent.peersConnected,
            "peers": torrent.peers,
            "peersFrom": torrent.peersFrom,
            "peersGettingFromUs": torrent.peersGettingFromUs,
            "peersSendingToUs": torrent.peersSendingToUs,
            "percentDone": torrent.percentDone,
            "uploadRatio": torrent.uploadRatio,
            "soubory": {file["name"]: file for file in soubory_info}
        }
        torrents_info[torrent.id] = data_torrentu

# Rozhodnutí o frontách (prioritizace_fronty.py)
logika_snizeni_priority(torrents_info, unwanted)
fronta_snizit = fronta(torrents_info, "snizit")
logika_zvyseni_priority(torrents_info)
fronta_zvysit = fronta(torrents_info, "zvysit")

# Výpis informací o torrentech
vypsat_torrent_info(torrents_info)


def zadost():
    """
    zadost o více peerů
    """
    for tr_id, info in torrents_info.items():
        if info['isFinished'] == False:
#            print(f"Požaduji více peerů: Torrent ID {tr_id}")
            client.reannounce([tr_id])


# Změna spuštění front, paralelně vše co je ve frontě snížit a
# po doběhnutí paralelně vše co je ve frontě zvýšit
def zmenit_prioritu(tr_id, fname, chceme_zvysit):
    """
    Zpracování front
    """

    if chceme_zvysit:
        client.change_torrent(tr_id, files_wanted=[fname])
        print(f"Zvýšena priorita: Torrent ID {tr_id}, Soubor: {fname}")
    else:
        client.change_torrent(tr_id, files_unwanted=[fname])
        print(f"Snížena priorita: Torrent ID {tr_id}, Soubor: {fname}")

    # Aktualizace stavu zpracovano ve slovníku
    for torrent_info in torrents_info.values():
        if fname in torrent_info['soubory']:
            torrent_info['soubory'][fname]['zpracovano'] = True

# Inicializace a spuštění vláken pro snížení priority
threads_snizit = []
for tr_id, fname in fronta_snizit:
    t = threading.Thread(target=zmenit_prioritu, args=(tr_id, fname, False))
    threads_snizit.append(t)
    t.start()

# Čekání na dokončení vláken pro snížení priority
for t in threads_snizit:
    t.join()

# Inicializace a spuštění vláken pro zvýšení priority
threads_zvysit = []
for tr_id, fname in fronta_zvysit:
    t = threading.Thread(target=zmenit_prioritu, args=(tr_id, fname, True))
    threads_zvysit.append(t)
    t.start()

# Čekání na dokončení vláken pro zvýšení priority
for t in threads_zvysit:
    t.join()

# Požádání o více protějšků:
zadost()