#!/bin/bash
# Accende Jarvis: server (pagina web e cervello), bot Telegram, controllo della posta e orecchio col microfono.
# Le parti senza impostazioni nel .env (Telegram, posta) si spengono da sole con un messaggio.
# Per spegnere tutto: Ctrl+C in questa finestra.
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
[ -x .venv/bin/python ] && PY=.venv/bin/python
$PY server.py >> server.log 2>&1 &
sleep 3
$PY telegram_bot.py >> telegram.log 2>&1 &
$PY controlla_posta.py >> posta.log 2>&1 &
if [ -d modelli/vosk-it ]; then $PY ascolta_sveglia.py >> ascolto.log 2>&1 & fi
PORTA=$(grep -E '^JARVIS_PORTA=' .env 2>/dev/null | cut -d= -f2 | tr -d ' ')
echo "Jarvis acceso: apri http://localhost:${PORTA:-8765}  (registri: server.log, telegram.log, posta.log, ascolto.log)"
trap 'kill $(jobs -p) 2>/dev/null; echo; echo "Jarvis spento."' INT TERM
wait
