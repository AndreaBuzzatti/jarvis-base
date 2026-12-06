"""Impostazioni di Jarvis: legge il file .env (vedi .env.example) e dà valori di partenza sensati.

Ogni programma di Jarvis fa:  from impostazioni import env, nome_utente
"""
from pathlib import Path

CARTELLA = Path(__file__).resolve().parent
FILE_ENV = CARTELLA / ".env"


def _leggi_env():
    valori = {}
    if not FILE_ENV.exists():
        raise SystemExit("Manca il file .env: copia .env.example in .env e inserisci le tue chiavi (vedi README).")
    for riga in FILE_ENV.read_text(encoding="utf-8-sig").splitlines():
        riga = riga.strip()
        if "=" in riga and not riga.startswith("#"):
            chiave, valore = riga.split("=", 1)
            valore = valore.split(" #", 1)[0].split("\t#", 1)[0]      # commenti in fondo alla riga
            valori[chiave.strip()] = valore.strip().strip('"').strip("'")
    return valori


env = _leggi_env()

if not (env.get("GROQ_API_KEY") or env.get("GEMINI_API_KEY")):
    raise SystemExit("Nel file .env serve almeno una chiave del cervello: GROQ_API_KEY o GEMINI_API_KEY (gratuite, vedi README).")


def nome_utente():
    """Come Jarvis chiama chi lo usa (NOME nel .env)."""
    return env.get("NOME", "").strip()


def titolo():
    """Come Jarvis si rivolge all'utente: di base "signore" (TITOLO nel .env, per esempio "signora")."""
    return env.get("TITOLO", "signore").strip() or "signore"


PORTA = int(env.get("JARVIS_PORTA", "8765"))
HOST = env.get("JARVIS_HOST", "127.0.0.1")   # 127.0.0.1 = solo questo computer; 0.0.0.0 = anche la rete di casa
