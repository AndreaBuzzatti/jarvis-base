@echo off
rem 11/12: L'UNICO FILE DA APRIRE su Windows (doppio clic). La prima volta installa Jarvis e chiede la chiave,
rem poi lo accende. Le volte dopo lo accende e basta. Per spegnerlo: chiudi la finestra nera.
setlocal
chcp 65001 >nul
cd /d "%~dp0"
title J.A.R.V.I.S.
if exist ".venv\Scripts\python.exe" goto accendi
echo Prima volta: installo Jarvis (qualche minuto, poi si accende da solo).
call installa.bat --da-avvia
if errorlevel 1 (
  echo.
  echo [!] Installazione non riuscita: leggi il messaggio qui sopra, poi riapri AVVIA_JARVIS.bat.
  pause
  exit /b 1
)
:accendi
set PYTHONUTF8=1
".venv\Scripts\python.exe" avvia.py %*
echo.
pause
