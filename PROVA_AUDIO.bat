@echo off
rem 11/12: prova di microfono e altoparlanti (elenco dei dispositivi, registra 3 secondi e riascolta)
chcp 65001 >nul
cd /d "%~dp0"
title Jarvis - prova audio
if not exist ".venv\Scripts\python.exe" (
  echo Jarvis non e' ancora installato: prima fai doppio clic su AVVIA_JARVIS.bat
  pause
  exit /b 1
)
set PYTHONUTF8=1
".venv\Scripts\python.exe" prova_audio.py
