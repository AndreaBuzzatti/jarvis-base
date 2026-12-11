"""
Jarvis – dove si trova il server (per l'orecchio, ascolta_sveglia.py).
  1. se esiste la variabile JARVIS_SERVER, vale quella;
  2. altrimenti, se esiste il file server_jarvis.txt accanto a questi script, vale il suo contenuto;
  3. altrimenti è http://127.0.0.1:<JARVIS_PORTA del .env, di base 8765> (tutto sullo stesso computer).
     127.0.0.1 e non "localhost": su Windows "localhost" prova prima un'altra strada (IPv6) che il server non
     ascolta, e ogni chiamata perdeva circa 2 secondi (voce a scatti, risveglio lento).
Serve solo se il microfono è su un computer diverso da quello del server:
    echo http://indirizzo-del-server:8765 > server_jarvis.txt
"""
import os
from pathlib import Path


def _porta():
    """JARVIS_PORTA del .env, se c'è (prima l'orecchio usava sempre 8765)."""
    try:
        for riga in (Path(__file__).resolve().parent / ".env").read_text(encoding="utf-8-sig").splitlines():
            if riga.strip().startswith("JARVIS_PORTA="):
                return int(riga.split("=", 1)[1].split("#", 1)[0].strip())
    except Exception:
        pass
    return 8765


def indirizzo_server():
    valore = os.environ.get("JARVIS_SERVER", "").strip()
    if not valore:
        f = Path(__file__).resolve().parent / "server_jarvis.txt"
        try:
            valore = f.read_text(encoding="utf-8-sig").strip().splitlines()[0].strip()
        except Exception:
            valore = ""
    valore = (valore or f"http://127.0.0.1:{_porta()}").rstrip("/")
    if not valore.startswith("http"):
        valore = "http://" + valore
    return valore


SERVER = indirizzo_server()
