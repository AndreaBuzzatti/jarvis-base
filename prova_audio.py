"""Prova di microfono e altoparlanti (11/12): elenca i dispositivi, registra 3 secondi e li fa riascoltare.

Uso:  PROVA_AUDIO.bat (Windows, doppio clic)   oppure   .venv/bin/python prova_audio.py (Mac e Linux)
Se Jarvis non ti sente o non lo senti, qui scopri il numero del dispositivo giusto e lo scrivi nel file .env:
    MICROFONO=3         (oppure una parte del nome, per esempio MICROFONO=USB)
    ALTOPARLANTE=5
"""
import sys
import time

import numpy as np
import sounddevice as sd

import piattaforma

try:
    from impostazioni import env
except BaseException:
    env = {}

microfono = piattaforma.dispositivo(env.get("MICROFONO", ""))
altoparlante = piattaforma.dispositivo(env.get("ALTOPARLANTE", ""))
predefiniti = sd.default.device
print("\nDispositivi audio di questo computer:\n")
for i, d in enumerate(sd.query_devices()):
    tipo = []
    if d["max_input_channels"] > 0:
        tipo.append("MICROFONO" + (" (predefinito)" if i == predefiniti[0] else ""))
    if d["max_output_channels"] > 0:
        tipo.append("ALTOPARLANTE" + (" (predefinito)" if i == predefiniti[1] else ""))
    print(f"  {i:3d}  {d['name'][:50]:50s}  {' + '.join(tipo)}")
print("\nNel .env adesso: MICROFONO=" + str(env.get("MICROFONO", "") or "(predefinito)") +
      "  ALTOPARLANTE=" + str(env.get("ALTOPARLANTE", "") or "(predefinito)"))

try:
    info = sd.query_devices(microfono, "input")
    frequenza = int(info["default_samplerate"])
    input(f"\nPremi Invio e PARLA per 3 secondi nel microfono \"{info['name']}\"...")
    registrato = sd.rec(int(3 * frequenza), samplerate=frequenza, channels=1, dtype="int16", device=microfono)
    sd.wait()
    livello = int(np.abs(registrato).max()) if registrato.size else 0
    barra = "#" * min(40, livello // 800)
    print(f"Volume sentito: {barra or '(niente)'}  ({livello})")
    if livello < 300:
        print("Il microfono manda solo silenzio. Su Windows: Impostazioni > Privacy e sicurezza > Microfono > attiva "
              "\"Consenti alle app desktop di accedere al microfono\". Oppure prova un altro numero con MICROFONO= nel .env.")
    print("Ora lo riascolti dagli altoparlanti...")
    sd.play(registrato, frequenza, device=altoparlante)
    sd.wait()
    print("Se hai sentito la tua voce, microfono e altoparlanti vanno bene.")
except Exception as e:
    print("\nProva non riuscita:", e)
    print("Scegli un altro dispositivo dall'elenco qui sopra e scrivi il numero nel file .env (MICROFONO= o ALTOPARLANTE=).")
if sys.platform == "win32":
    input("\nPremi Invio per chiudere...")
