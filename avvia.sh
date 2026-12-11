#!/bin/bash
# Accende Jarvis su Mac e Linux: server, Telegram, posta e orecchio (lo fa avvia.py, come su Windows).
# avvia.py controlla le chiavi e dice "Jarvis acceso" solo se il server è partito davvero (11/12, issue #1).
# Per spegnere tutto: Ctrl+C in questa finestra.
cd "$(dirname "$0")" || exit 1
if [ ! -x .venv/bin/python ]; then
  echo "Jarvis non è ancora installato: prima lancia ./installa.sh"
  exit 1
fi
exec .venv/bin/python avvia.py "$@"
