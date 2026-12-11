#!/bin/bash
# 11/12: IL FILE DA APRIRE sul Mac (doppio clic nel Finder). La prima volta installa Jarvis e chiede la chiave,
# poi lo accende. Le volte dopo lo accende e basta. Per spegnerlo: chiudi la finestra del Terminale (o Ctrl+C).
cd "$(dirname "$0")" || exit 1
if [ ! -x .venv/bin/python ]; then
  echo "Prima volta: installo Jarvis (qualche minuto, poi si accende da solo)."
  if ! ./installa.sh; then
    read -r -p "Installazione non riuscita: leggi il messaggio qui sopra, poi premi Invio per chiudere." _
    exit 1
  fi
fi
.venv/bin/python avvia.py "$@"
read -r -p "Jarvis è spento. Premi Invio per chiudere la finestra." _
