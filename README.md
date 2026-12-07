# J.A.R.V.I.S. 1.0 Base

Un assistente personale **in italiano**, ispirato al maggiordomo digitale dei film: lo chiami con la voce
("Svegliati Jarvis"), gli scrivi da una pagina web con il nucleo animato, lo usi dallo smartphone o da Telegram,
e ti tiene d'occhio la posta. Funziona con **servizi gratuiti** e la voce gira **sul tuo computer**.

> 📌 **Prima di tutto: non è un'app per il telefono.**
> Jarvis si installa su un **computer**: un Mac, un PC Windows o un mini PC (anche Linux). Una volta acceso sul
> computer, lo usi **anche dallo smartphone**, dal browser o da Telegram. Scaricare questi file sul telefono non serve:
> lì non funzionano.

> 🚀 **Non si avvia con il doppio clic sui file `.py`**: si aprirebbero come testo (per esempio nel Blocco note su
> Windows). Si avvia con i comandi della sezione [Come avviarlo](#come-avviarlo-passo-per-passo) (su Windows anche con
> il doppio clic su `installa.bat` e `avvia.bat`), oppure chiedendo a un'AI come Claude Code di installarlo e avviarlo
> per te.

> 📥 **Scaricalo da qui, non farlo ricostruire da zero a un'AI**: ogni volta ti darebbe istruzioni diverse
> ([perché](#scaricalo-non-farlo-ricostruire-a-unai)). Il codice è **aperto e modificabile a piacere**: puoi aggiungere
> funzioni con Claude Code o un'altra AI, una alla volta ([come](#è-tuo-modificalo-come-vuoi)).

> 🧩 **Questa è la versione Base**: un punto di partenza, con la prima interfaccia e le funzioni essenziali.
> Una versione più completa è nei miei pensieri, ma non c'è ancora nessuna data.

> 🇬🇧 *Italian-language personal assistant (voice wake word, web HUD, Telegram, Gmail digest) built on free services:
> Groq/Gemini for the brain, local Kokoro TTS and Vosk wake word. Runs on macOS, Windows and Linux. See "Come avviarlo"
> below: commands are the same in any language. Provided as is, without warranty or support.*

<p align="center"><img src="immagini/hud-mac.jpg" alt="L'HUD di J.A.R.V.I.S. sulla scrivania del Mac" width="900"></p>

> 💙 **Ti piace Jarvis?** Lo sviluppo va avanti sul mio canale: supportami iscrivendoti e guarda i video per idee e
> ispirazione per il tuo Jarvis → [YouTube](https://www.youtube.com/@andreabuzzatti) ·
> [Instagram](https://www.instagram.com/andreabuzzatti) · [TikTok](https://www.tiktok.com/@andreabuzzatti)

---

## Cosa sa fare

| | |
|---|---|
| 🎙️ **Voce** | Dì *"Svegliati Jarvis"* e parla. Ascolto della parola di risveglio offline (Vosk), voce naturale locale (Kokoro). Con *"Svegliati Jarvis, sono a casa"* ti dà il bentornato con il meteo. |
| 🖥️ **Pagina web** | Il pannello J.A.R.V.I.S. con il nucleo di neuroni animato, ora, meteo, stato dei servizi e la rete dei tuoi appunti. Si apre nel browser, anche come "app" sulla schermata Home dello smartphone. |
| 🧠 **Cervello gratuito** | Risposte veloci con **Groq** ([vedi sotto](#il-cervello-groq-con-la-q)), Gemini di riserva. *"Jarvis ragiona"* attiva la modalità di ragionamento approfondito. Ricerca sul web facoltativa (Tavily). |
| 📝 **Appunti** | *"Appunta: …"* salva una nota; *"Cosa ho scritto su …?"* la ritrova per significato, non solo per parole. |
| ✉️ **Posta** | *"Ci sono email importanti?"* riassume la casella Gmail. Ogni mezz'ora Jarvis ti avvisa su Telegram solo delle email che contano (proposte, scadenze, persone che aspettano una risposta). Sola lettura: non tocca mai le tue email. |
| 📱 **Telegram** | Scrivi o manda un vocale a Jarvis da ovunque: ai vocali risponde con un vocale. *"Mandamelo su Telegram"* ti invia l'ultima risposta da copiare. |
| 💠 **HUD sulla scrivania** | Sulla scrivania del Mac (e, in prova, di Windows): pannello blu trasparente (ora, meteo, batteria, servizi, posta), un globo indipendente che cambia colore quando Jarvis ascolta, pensa o parla, finestre a vetro (posta importante, rete degli appunti, conversazione) che si dissolvono quando lavori in un'altra app, e la finestra delle note da copiare. |

---

## Come appare

*Immagini di esempio con dati di prova (utente "Mario", meteo di Milano).*

### HUD sulla scrivania
Direttamente sulla scrivania, sopra le altre app: il pannello blu a sinistra, il **globo** al centro, le **finestre a
vetro** a destra (posta importante, rete degli appunti, conversazione) e la **nota** con il testo appena inviato su
Telegram, pronta da copiare.

<img src="immagini/hud-mac.jpg" alt="HUD di Jarvis sul Mac con globo e finestre di vetro" width="900">

Il **globo** cambia colore con quello che fa Jarvis: blu a riposo, oro mentre ascolta, arancio e più grande mentre parla.

<img src="immagini/globo.jpg" alt="Il globo di Jarvis a riposo, in ascolto e mentre parla" width="900">

### Versione web: Mac, nel browser
La pagina completa: nucleo animato al centro, ora, meteo, batteria e servizi a sinistra, suggerimenti a destra,
la chat in basso. Le linee sottili sullo sfondo sono la rete dei tuoi appunti.

<img src="immagini/mac.jpg" alt="Jarvis nel browser del Mac" width="900">

### Versione web: tablet
<img src="immagini/tablet.jpg" alt="Jarvis su tablet" width="800">

### Versione web: smartphone
Il nucleo in alto e la chat in basso, da aggiungere alla schermata Home come un'app.

<img src="immagini/smartphone.jpg" alt="Jarvis su smartphone" width="300">

---

## Supporta il progetto 💙

Jarvis è nato e cresce sul mio canale. Se il progetto ti è utile, **supportami iscrivendoti al canale YouTube** e vai
a guardare i miei video: ci trovi molti altri contenuti che possono darti spunti e ispirazione per modificare e far
crescere il tuo Jarvis.

- ▶️ **YouTube**: [youtube.com/@andreabuzzatti](https://www.youtube.com/@andreabuzzatti)
- 📸 **Instagram**: [instagram.com/andreabuzzatti](https://www.instagram.com/andreabuzzatti)
- 🎵 **TikTok**: [tiktok.com/@andreabuzzatti](https://www.tiktok.com/@andreabuzzatti)

---

## Scaricalo, non farlo ricostruire a un'AI

Il modo più semplice e sicuro è **scaricare questo progetto** così com'è (pulsante verde **Code** → **Download ZIP**,
oppure `git clone`). Se chiedi a un'AI di "rifarti Jarvis da zero", ogni volta ti darà istruzioni e codice diversi,
spesso incompleti: perdi tempo e difficilmente ottieni lo stesso risultato. Parti da qui e, se vuoi, fai modificare
all'AI questo progetto ([vedi sotto](#è-tuo-modificalo-come-vuoi)).

## Il cervello: Groq (con la q)

Jarvis pensa con **Groq**, scritto con la **q**: è un servizio che fa girare modelli di intelligenza artificiale molto
velocemente e ha una **chiave gratuita**. Non c'entra niente con *Grok*, l'AI di Elon Musk.

- Non usa **Ollama** e non serve installare un modello di AI sul computer: il cervello lavora su Groq, su internet.
- **Gemini** di Google (anche lui con chiave gratuita) fa da riserva quando Groq non risponde.
- Sul tuo computer girano solo la **voce** (Kokoro) e l'**ascolto** di "Svegliati Jarvis" (Vosk).

È un **sistema misto** per una ragione precisa: io lo faccio girare su un **mini PC economico con processore i3, senza
scheda video**, che non ce la farebbe a far pensare un modello di AI in locale. Così la voce e l'ascolto restano in
casa, mentre il cervello lavora online con piani gratuiti.

### Quanto costa

- **Groq**: piano gratuito, **senza carta di credito**. Ha dei limiti di richieste **al minuto** e **al giorno** (le
  cifre esatte sono sul sito di Groq e cambiano nel tempo): per l'uso di una persona bastano. Quando Groq si ferma,
  subentra **Gemini** come riserva, anche lui con chiave gratuita.
- **Voce, ascolto, pagina web, Telegram**: gratuiti.
- **Claude Code** (se vuoi usarlo per modificare Jarvis) richiede un **abbonamento** a pagamento. Non serve per usare
  Jarvis: tutto il resto è gratuito.

### Perché è veloce anche su un computer economico

La velocità non viene dal computer ma da come è fatto:
- il cervello è **Groq**, che risponde in una frazione di secondo;
- **Gemini** si usa **solo come riserva**, quando Groq non risponde, non insieme a lui;
- la voce **parla a pezzi**: comincia con la prima frase senza aspettare di aver preparato tutta la risposta.

---

## Come avviarlo, passo per passo

### Cosa serve

- Un computer acceso quando vuoi usare Jarvis: **Mac**, **PC Windows 10/11**, oppure un mini PC o un Raspberry Pi 5
  con Linux.
- **Python 3.10–3.13** (su Windows lo installa da solo `installa.bat`).
- Un **microfono** e un **altoparlante** se vuoi parlargli (un vivavoce USB è l'ideale: [vedi i consigli](#microfono-consigli-contro-eco-e-rumori)).
- Almeno una chiave gratuita del cervello: **Groq** o **Gemini** ([vedi sotto](#le-chiavi-tutte-gratuite)).

> ⚠️ **Nota sulla versione Windows**
> Jarvis è nato e lo uso su **Mac** (e su un mini PC Linux). La versione per Windows l'ho preparata **per cortesia**,
> perché in tanti me l'avete chiesta: l'ho fatta **adattare da Claude Code** e **non l'ho testata su un PC Windows vero**: è passata solo una prova
> automatica, senza microfono, casse e schermo. Può darsi che qualcosa non funzioni: la parte più delicata sono
> **voce e microfono**. Se qualcosa non va, puoi chiedere a un'AI di adattartelo al tuo PC.
> È fornita **senza alcuna responsabilità** da parte mia, come il resto del progetto ([vedi "Così com'è"](#così-comè)).

### 🪟 Windows: il modo facile (doppio clic)

Non serve il Terminale.

1. Scarica Jarvis: in alto in questa pagina premi il pulsante verde **Code** → **Download ZIP**.
2. Apri lo ZIP ed **estrai la cartella** dove vuoi, per esempio in Documenti (tasto destro → *Estrai tutto*).
   Non lanciarlo da dentro lo ZIP.
3. Nella cartella fai **doppio clic su `installa.bat`**. Installa Python se manca, i pacchetti di Jarvis, la voce e
   l'orecchio (circa 400 MB, qualche minuto), poi apre il file `.env` nel Blocco note: incolla almeno una chiave del
   cervello (`GROQ_API_KEY` o `GEMINI_API_KEY`), salva e chiudi.
4. **Doppio clic su `avvia.bat`**: Jarvis si accende e si apre il browser. Per spegnerlo chiudi la finestra nera.
5. Facoltativo: con Jarvis acceso, **doppio clic su `avvia_hud.bat`** per il globo e le finestre sulla scrivania.

Da sapere:
- Se Windows mostra *"Windows ha protetto il PC"*, premi **Ulteriori informazioni** → **Esegui comunque**: succede con
  tutti i file `.bat` scaricati da internet.
- `installa.bat` prova a installare anche **ffmpeg** (serve per i vocali di risposta su Telegram): se non ci riesce,
  Jarvis funziona lo stesso.
- Sui portatili Windows con processore **ARM** (Snapdragon) l'ascolto di "Svegliati Jarvis" non è disponibile:
  il resto funziona. Con processori **Intel** o **AMD** funziona tutto.

### 🪟 Windows: a mano, con i comandi

Il progetto è nato su **Mac** e gira anche su **Linux**: per questo molti comandi che trovi in giro (e più sotto, nella
parte Mac) usano `.venv/bin/...`. **Su Windows quei comandi non funzionano**: la cartella si chiama `.venv\Scripts\` e
le barre vanno al contrario. Ecco gli equivalenti, da incollare uno alla volta nel **Prompt dei comandi** (tasto
Windows → scrivi `cmd` → Invio):

```bat
cd %USERPROFILE%\Documents\jarvis-base
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python scarica_modelli.py
copy .env.example .env
notepad .env
.venv\Scripts\python avvia.py
```

- La prima riga va adattata se hai messo la cartella altrove (se l'hai scaricata come ZIP potrebbe chiamarsi
  `jarvis-base-main`).
- Nel Blocco note che si apre inserisci le tue chiavi, salva e chiudi; poi lancia l'ultima riga.
- Per l'HUD sulla scrivania: `.venv\Scripts\pip install -r requirements-hud.txt` e poi, con Jarvis acceso,
  `.venv\Scripts\python avvia.py --hud`.

In alternativa puoi **chiedere a un'AI** (Claude, ChatGPT…) di adattarti un comando a Windows: incollale il comando
che non funziona e scrivile che sei su Windows.

### 🍎 Mac e 🐧 Linux

Apri il **Terminale** (sul Mac: Cmd+Spazio → scrivi `Terminale` → Invio) e incolla questi comandi uno alla volta:

```bash
git clone https://github.com/AndreaBuzzatti/jarvis-base.git
cd jarvis-base
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
./scarica_modelli.sh
cp .env.example .env
open -e .env
./avvia.sh
```

- `./scarica_modelli.sh` scarica la voce e l'orecchio (circa 400 MB, una volta sola).
- `open -e .env` apre il file delle impostazioni nel TextEdit del Mac: inserisci le tue chiavi, salva e chiudi.
  Su Linux usa `nano .env` (salvi con Ctrl+O, Invio, poi esci con Ctrl+X).
- Poi apri **http://localhost:8765** nel browser. Ecco Jarvis. Per spegnerlo: Ctrl+C nel Terminale.
- Per riaccenderlo le volte successive: `cd jarvis-base` e poi `./avvia.sh`.
- Per i vocali di Telegram serve `ffmpeg`: `brew install ffmpeg` sul Mac, `sudo apt install ffmpeg` su Linux.
  Su Linux, per il microfono, serve anche `sudo apt install libportaudio2`.

### Le chiavi (tutte gratuite)

Si scrivono nel file `.env`, che resta solo sul tuo computer.

| Chiave | Dove si prende | Serve per |
|---|---|---|
| `GROQ_API_KEY` | [console.groq.com/keys](https://console.groq.com/keys) | il cervello veloce, i vocali di Telegram |
| `GEMINI_API_KEY` | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | cervello di riserva, appunti per significato, voce di riserva |
| `TAVILY_API_KEY` | [app.tavily.com](https://app.tavily.com) | ricerca sul web (facoltativa) |

Basta una delle prime due; con entrambe Jarvis è più affidabile.

### 🔐 Le tue chiavi sono solo tue

- Ognuno usa **le proprie chiavi**, create con il proprio account: nel progetto non ce n'è nessuna.
- Le chiavi vanno **solo** nel file `.env` sul tuo computer. È un file privato: **non condividerlo mai con nessuno**,
  non incollarlo in una chat (nemmeno con un'AI), non mandarlo per email e non caricarlo su GitHub
  (questo progetto lo esclude già da solo).
- Attento anche agli screenshot e ai video: non inquadrare mai il file `.env` aperto.
- Se una chiave finisce per sbaglio in mano ad altri, **cancellala** dal sito dove l'hai creata e creane una nuova.

### Telegram (facoltativo)

1. In Telegram scrivi a **@BotFather** → `/newbot` → scegli un nome. Ti dà il **token**: mettilo in `TELEGRAM_BOT_TOKEN`.
2. Scrivi un messaggio qualsiasi al tuo nuovo bot.
3. Per la **chat ID**, il modo più facile: in Telegram scrivi a **@userinfobot**, che ti risponde con il tuo numero
   (`Id`). Quel numero va in `TELEGRAM_CHAT_ID`.
   In alternativa apri nel browser `https://api.telegram.org/bot<IL-TUO-TOKEN>/getUpdates` e cerca
   `"chat":{"id":123456789`.

Telegram è **del tutto facoltativo**: senza, Jarvis funziona lo stesso con la voce e la pagina web.

Jarvis risponde **solo** a quella chat.

### Posta Gmail (facoltativa)

1. Sul tuo account Google attiva la **verifica in due passaggi**.
2. Vai su [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords) e crea una
   **password per le app** (16 lettere).
3. Mettila in `GMAIL_PASSWORD_APP` e il tuo indirizzo in `GMAIL_INDIRIZZO`. In `EMAIL_ESCLUDI` puoi elencare i mittenti
   da ignorare (banche, negozi…).

### L'HUD sulla scrivania (facoltativo)

Sul Mac, con Jarvis già acceso (`./avvia.sh`), in un'altra finestra del Terminale:

```bash
cd jarvis-base
.venv/bin/pip install -r requirements-hud.txt
./avvia_hud.sh
```

Su Windows: doppio clic su `avvia_hud.bat`.

Le finestre si trascinano e ricordano la posizione. Il tasto **FINESTRE** sotto il globo passa da *auto* (si
dissolvono quando lavori in un'altra app) a *sempre* a *nascoste*. Se Jarvis gira su un altro computer di casa, scrivi
il suo indirizzo in un file `server_jarvis.txt` (per esempio `http://192.168.1.50:8765`).

### Dallo smartphone

Jarvis resta acceso sul computer; il telefono serve solo per aprire la sua pagina.

Nel `.env` metti `JARVIS_HOST=0.0.0.0` e riavvia. Dallo smartphone, sulla stessa rete Wi‑Fi, apri
`http://<indirizzo-del-computer>:8765` e aggiungi la pagina alla schermata Home: diventa un'app.
La chat e la voce di Jarvis funzionano subito; per parlargli **dal microfono dello smartphone** il browser vuole una
connessione sicura (HTTPS), quindi da fuori casa usa Telegram.

> ⚠️ Non aprire mai Jarvis direttamente a internet (port forwarding): legge la tua posta e i tuoi appunti.
> Per usarlo da fuori casa c'è Telegram, oppure una rete privata come Tailscale.

---

## Microfono: consigli contro eco e rumori

Quasi tutti i problemi di voce dipendono dal microfono, non da Jarvis. Prima di tutto:

1. **Dai il permesso al microfono.**
   - Mac: *Impostazioni di Sistema → Privacy e sicurezza → Microfono* e attiva il **Terminale** (o l'app da cui
     lanci Jarvis).
   - Windows: *Impostazioni → Privacy e sicurezza → Microfono* e attiva **Consenti alle app desktop di accedere al
     microfono**.
2. **Scegli il dispositivo giusto.** Jarvis usa il microfono e l'altoparlante **predefiniti** del computer: impostali
   nelle impostazioni audio del sistema (Mac: *Impostazioni di Sistema → Suono*; Windows: *Impostazioni → Sistema →
   Audio*) **prima** di accendere Jarvis. Se li cambi o colleghi un microfono nuovo, riavvia Jarvis.
3. **Un solo microfono per dispositivo.** Se il computer ha più microfoni (quello interno, la webcam, le cuffie…),
   scegline uno e scollega o disattiva gli altri. E non far ascoltare due dispositivi nella stessa stanza: risponderebbero
   in due o si sentirebbero a vicenda.
4. **Preferisci un vivavoce con cancellazione dell'eco**, per esempio un **Anker PowerConf**: microfono e altoparlante
   nello stesso apparecchio, che toglie da solo la voce di Jarvis da quello che sente. È la soluzione che funziona meglio.
5. **Spegni il microfono mentre Jarvis parla** se usi casse e microfono separati (o le casse sono molto alte): altrimenti
   il microfono riascolta la voce di Jarvis e può confondersi. In alternativa usa le cuffie.

Per controllare cosa sente Jarvis, prova l'ascolto senza risposte: `python ascolta_sveglia.py --prova` (su Windows
`.venv\Scripts\python ascolta_sveglia.py --prova`) stampa sullo schermo quello che capisce.

---

## Come si parla con Jarvis

- **"Svegliati Jarvis"** / **"Jarvis, sei sveglio?"** → si mette in ascolto. Poi parla normalmente.
- **"Svegliati Jarvis, sono a casa"** → bentornato con il meteo.
- **"Grazie Jarvis"**, **"basta così"**, **"torna in standby"** → torna ad aspettare.
- **"Jarvis ragiona"** → ragionamento approfondito; **"rapido"** per tornare normale.
- **"Appunta: …"**, **"Cosa ho scritto su …?"**
- **"Ci sono email importanti?"**, **"Riassumimi la posta"**
- **"Mandamelo su Telegram"**, **"Scrivimi su Telegram una lista della spesa"**
- **"Cerca le notizie su …"** (con Tavily)

## È tuo: modificalo come vuoi

Il codice è **aperto**: puoi leggerlo, cambiarlo e aggiungere quello che ti serve. Non serve essere programmatori:
puoi farti aiutare da **Claude Code** o da un'altra AI. Qualche consiglio:

- apri la cartella di Jarvis con l'AI e chiedi **una funzione alla volta** (per esempio "aggiungi il comando *che ore
  sono a Tokyo*"), poi provala prima di chiedere la successiva;
- prima di modifiche grandi tieni una **copia della cartella** funzionante, così puoi sempre tornare indietro;
- non dare mai all'AI il contenuto del file `.env` ([vedi sopra](#-le-tue-chiavi-sono-solo-tue)).

## Avvio automatico (Linux)

Nella cartella `servizi/` ci sono i servizi systemd. Copiali e attivali per il tuo utente:

```bash
mkdir -p ~/.config/systemd/user
cp servizi/*.service ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now jarvis-server jarvis-telegram jarvis-posta jarvis-sveglia
sudo loginctl enable-linger $USER     # così partono anche senza fare login
```

I servizi si aspettano il progetto in `~/jarvis-base`: se è altrove, modifica le righe `WorkingDirectory` ed `ExecStart`.

## Come è fatto

| File | Cosa fa |
|---|---|
| `server.py` | il cuore: cervello, posta, Telegram, voce e la pagina web (porta 8765) |
| `ascolta_sveglia.py` | l'orecchio: ascolta il microfono offline e parla con l'altoparlante |
| `telegram_bot.py` | il bot Telegram (testo e vocali) |
| `controlla_posta.py` | il controllo periodico della posta con avviso su Telegram |
| `cervello.py` | gli appunti: ricerca per significato e rete disegnata nella pagina |
| `voce_locale.py` | la voce Kokoro (miscela di due voci, una italiana) |
| `web/index.html` | la pagina J.A.R.V.I.S. |
| `jarvis_hud.py`, `jarvis_nucleo.py`, `jarvis_finestre.py`, `jarvis_note.py` | l'HUD per Mac e Windows: pannello, globo, finestre a vetro, note |
| `impostazioni.py` | legge il file `.env` |
| `piattaforma.py` | le differenze tra Mac, Windows e Linux (audio, voce di riserva, batteria, app in primo piano) |
| `installa.bat`, `avvia.bat`, `avvia_hud.bat`, `avvia.py` | installazione e avvio su Windows (doppio clic) |
| `scarica_modelli.py` | scarica la voce Kokoro e il modello Vosk (su ogni sistema) |

## Privacy

- La voce e l'ascolto della parola di risveglio girano sul tuo computer.
- Il testo delle domande va al servizio del cervello che configuri (Groq e/o Gemini) secondo le loro condizioni.
- Le email e gli appunti vengono mandati al cervello solo quando li chiedi, e mai a Groq insieme alla cronologia.
- Chiavi, appunti e copie della voce restano nella cartella del progetto e sono esclusi da Git (`.gitignore`).

## Così com'è

Jarvis Base è fornito **così com'è**, gratuitamente, **senza garanzie e senza assistenza**: lo condivido come punto di
partenza, ma non posso aiutare a installarlo o a risolvere i problemi di ciascuno. Se trovi un errore puoi segnalarlo
nella scheda *Issues* di questa pagina (senza mai incollare le tue chiavi), senza garanzia di risposta.
Usandolo, ti assumi la responsabilità di come lo usi e dei servizi che colleghi.

## Ringraziamenti

[Kokoro](https://github.com/thewh1teagle/kokoro-onnx) (voce) · [Vosk](https://alphacephei.com/vosk/) (ascolto) ·
[Groq](https://groq.com) e [Gemini](https://ai.google.dev) (cervello) · [Tavily](https://tavily.com) (ricerca) ·
[Open-Meteo](https://open-meteo.com) (meteo) · font [Orbitron](https://fonts.google.com/specimen/Orbitron) (OFL).

Jarvis è un progetto amatoriale non collegato a Marvel o Disney.

## Licenza

[MIT](LICENSE): usalo, modificalo e condividilo liberamente.

## Offrimi un caffè

Jarvis base è gratis e lo resterà. Se ti è stato utile e ti va di supportare il progetto, puoi [offrirmi un caffè qui](https://ko-fi.com/andreabuzzatti). Non è obbligatorio, e grazie comunque 🙏
