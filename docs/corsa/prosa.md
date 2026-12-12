<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

#### L'approfondimento — `approfondimento`

Le **prime cinque notizie** hanno un approfondimento già scritto: nell'app c'è il pulsante
giallo *Approfondisci* sotto la notizia. **Dal 1 novembre 2026 è un articolo, non un
modulo a schede.** Mike leggeva solo «Cosa c'è sotto»: tappe, «chi lo dice» e «cosa
aspettarsi» li saltava, e il punto ripeteva il titolo — «lo vedo inconsistente e inutile».
Ha chiesto un pezzo che **vada in profondità senza ripetere quanto letto sopra**: che
spieghi, illumini, allarghi, con altri pareri, commenti social, grafici, statistiche, e che
consigli altri articoli, nomi, testate.

**Quali cinque.** Il rank segue l'importanza, e le prime cinque sono quelle che la meritano.
Se due delle cinque raccontano lo stesso fatto, i due approfondimenti devono guardarlo da
lati diversi (il 30 settembre: la produzione del Duo *come fabbrica*, i preordini *come
acquisto*).

```json
"approfondimento": {
  "titolo": "Il Mac touch non vuole cambiare il Mac",
  "punto": "Il sommario: una frase che apre l'angolo, non riassume la notizia",
  "numeri": [ {"valore": "2.899 $", "etichetta": "il 14 pollici, 400 più del mini-LED", "fonte": "MacRumors"} ],
  "sotto": ["Il testo: 2–3 paragrafi che spiegano, collegano, allargano"],
  "visivi": [ {"tipo": "stime", "titolo": "…", "didascalia": "…", …} ],
  "voci": [ {"chi": "Nabila Popal", "dove": "IDC", "tipo": "analista",
             "testo": "Il peggio deve ancora venire.", "link": "…", "segnale": "…"} ],
  "approfondire": [ {"tipo": "leggi|ascolta|guarda", "titolo": "…", "fonte": "…",
                     "durata": "85 min", "link": "…", "perche": "una riga: perché aprirlo"} ],
  "scritto": "2026-11-01"
}
```

Nell'app si legge dall'alto in basso, senza schede: il titolo grande, il sommario, i
numeri in una fascia (al massimo tre, grandi, con la fonte), il testo con il capolettera e
i grafici dopo il primo paragrafo, «Cosa ne dicono» con le voci, «Per andare oltre» con le
letture. L'esempio completo è l'edizione del 1 novembre 2026.

- **`titolo`** è suo, e non è il titolo della notizia detto in un altro modo: è l'angolo.
  «Perché Apple sfoca Area 51 ma lascia in chiaro Pearl Harbor», non «Apple Maps sfoca le
  basi». Il lint avvisa quando i due si somigliano troppo.
- **`sotto`** non ripete la descrizione della notizia: parte da dove quella finisce. Il
  meccanismo, il precedente, il confronto, le domande che restano.
- **`voci`** è quello che mancava: chi altro ne parla e cosa dice. `tipo` è `analista` ·
  `testata` · `apple` (un dirigente, un portavoce) · `esperto` (un recensore, uno
  sviluppatore) · `social` (un commento, un post) · `storia` (una frase del passato che
  torna). `testo` è una citazione vera **nella lingua originale, mai tradotta** (2 novembre
  2026: una frase di Ternus resta in inglese). Se le parole esatte non ci sono, la voce si
  scrive in italiano con parole nostre e porta `"parafrasi": true`: l'app la mostra senza
  virgolette, e non la usa mai come «L'ultima parola». **Mai l'etichetta «Parafrasi:» dentro
  il testo** (15 novembre 2026, Mike: «non ha senso in italiano»: il 14 e il 15 ne erano uscite
  dieci, una come «L'ultima parola»); l'app la toglie comunque, anche dalle edizioni vecchie, e
  il lint avvisa. Mai un'invenzione, mai un'attribuzione a chi l'ha solo ripresa. I commenti si prendono
  dove ci sono: il thread di Reddit (il suo RSS, `…/comments/<id>/.rss`, si legge senza
  chiave), Hacker News, i commenti di GSMArena e di 9to5Mac; `segnale` dice quanto pesa
  («il thread più discusso di r/apple», «1.180 punti su HN»). Un commento è un parere,
  non un fatto: «un lettore di GSMArena», mai «gli utenti».
- **`numeri`**: le cifre che fanno capire la scala, non quelle già nella notizia.
  `valore` è breve («+550%», «15 → 66 $», «20 mesi»), `etichetta` dice cosa misura.
- **`approfondire`**: 2–3 voci, **ogni link aperto e verificato**, mai l'articolo della
  notizia (c'è già «Leggi su»). Il precedente storico, l'inchiesta originale, il podcast
  sull'argomento preciso — puntata specifica, mai la home.

**Asciutto.** Si legge sul telefono: le misure, che il lint controlla.

| Campo | Massimo |
|---|---|
| `titolo` | 80 caratteri |
| `punto` | 300 caratteri |
| `sotto` | 3 paragrafi da 650 |
| `numeri` | 3 |
| `voci` | 4, da 240 caratteri |
| `approfondire` | 3 voci, `perche` entro 70 |

Sommario e paragrafi sono stati allargati l'11 novembre 2026 (da 200 e 450): Mike vuole una
prosa che scorra come un articolo, e i limiti stretti spingevano a comprimere fino al telegrafico.
Il resto delle misure non cambia.

Accorciare non autorizza ad arrotondare: «poco sopra il 60%» non diventa «al 60%», e la
stima della fonte di Jiemian non diventa la stima di Jiemian. **Non inventare nulla**, qui
più che altrove: ogni numero e ogni citazione devono stare negli articoli e nelle
discussioni letti. Si leggono **interi**. Tappe, «chi lo dice» e «cosa aspettarsi» non si
scrivono più: nelle edizioni vecchie restano nei dati, l'app non li mostra.

**Le visualizzazioni — il kit.** Il codice sta nell'app, l'edizione passa solo il tipo e i
numeri: dal database non arriva mai codice da eseguire. Almeno una per approfondimento,
quando c'è qualcosa da far vedere. Il lint respinge un tipo che l'app non conosce.

| `tipo` | Cosa mostra | Dati |
|---|---|---|
| `stime` | le stime nel tempo contro il dato vero (anelli e pallino pieno) | `punti: [{data, valore, tipo: stima\|dato, fonte}]`, `unita` |
| `barre` | grandezze a confronto, con le forchette min–max | `voci: [{etichetta, min, max, colore, nota}]`, `unita` |
| `resa` | una linea di montaggio: pezzi buoni e scarti, cursore della resa | `resa: 0.6`, `obiettivo`, `etichetta_obiettivo` |
| `esploso` | l'oggetto scomposto a strati, un tocco per strato | `strati: [{nome, nota, colore, stato: problema}]`, `invito` |
| `piega` | il Duo in 3D che si apre e si chiude, si trascina per girarlo | `interno`, `esterno`, `colori: [{nome, hex}]` |
| `anno` | l'anno come quadrante, con gli eventi e un obiettivo | `eventi: [{data, etichetta}]`, `obiettivo`, `centro` |
| `raggio` | una città di puntini: tocchi e il raggio avvisa chi c'è dentro | `raggio_km`, `lato_km`, `etichetta_raggio` |
| `flusso` | dove passano i soldi, oggi contro un'ipotesi | `oggi` e `agente`: `{etichetta, centro, incassa, nota}` |
| `onde` | la cancellazione del rumore: rumore, antirumore, quello che resta | — (pronta per la prima notizia sugli AirPods) |
| `densita` | i pixel visti da vicino, con un cursore per avvicinarsi e l'infrarosso che passa dai vuoti | `rapporto` (0,5 = metà densità), `zona`, `compensa` |
| `supporto` | uno schermo sul suo braccio, inclinabile, con le varianti (da banco, da parete) | `pollici`, `varianti: [{nome, base: semisfera\|piatta, nota}]`, `inclinazione` |
| `roadmap` | linee di prodotto per periodi: chip usciti, previsti, saltati (sul telefono diventa una linea del tempo) | `periodi`, `linee: [{nome, tappe: [{quando, chip, stato, nota}]}]` |
| `catena` | un processo passo per passo e la condizione che lo spezza (la patch, l'aggiornamento) | `passi: [{titolo, nota}]`, `rottura: {dopo, senza, etichetta, nota}`, `azione` |
| `chat` | una conversazione d'esempio che si scrive da sola | `contatto`, `messaggi: [{da: tu\|agente, testo, carrello, pulsante}]` |

Tutte vogliono `titolo` e `didascalia`, `fonte` quando i numeri vengono da qualcuno. Una
visualizzazione **illustrativa** lo dichiara nella didascalia («schema illustrativo»,
«puntini simulati»). I dati di `stime` si scrivono nell'edizione, non si prendono dal
registro: l'approfondimento deve stare in piedi da solo.

**Il visualista viene dopo la pubblicazione, mai prima.** Il 2 ottobre 2026 la corsa lo ha
aspettato 23 minuti prima di pubblicare e l'edizione è uscita con un'ora di ritardo. L'ordine è:
edizione scritta, immagini, lint, **`push.py`** (con i `visivi` vuoti) → visualista (chiamata
normale, non in background, senza `sleep` né `ListAgents` per aspettarlo; massimo 8 minuti) →
lint → `push.py`. Se il visualista non risponde in tempo, l'edizione è già
online senza grafici: meglio di un'edizione che non c'è.

**Il visualista.** Le visualizzazioni non le sceglie chi scrive l'edizione: le sceglie un agente
che fa solo questo, `.claude/agents/visualista.md`, chiamato dopo che gli approfondimenti sono
scritti. Il 1 ottobre 2026 Mike ha visto due «esploso» nella stessa edizione, uno su HomePad
dove non spiegava niente: «assicurati che siano sempre diverse e soprattutto adatte a
spiegare quello che stai spiegando». Il visualista parte da `python3 pipeline/visivi.py`
(ogni tipo con il suo **sì** e il suo **no**, cosa è uscito di recente) e segue tre regole:
la visualizzazione risponde alla domanda che a parole si capisce male; mai lo stesso tipo due
volte nella stessa edizione (il lint lo segnala); **se nessun tipo calza non se ne forza uno**,
si registra una richiesta con `visivi.py richiesta` e la notizia resta senza. Le richieste
aperte sono il lavoro per chi tocca l'app.

**Quando serve una visualizzazione che non c'è**, si costruisce nell'app: una funzione
`vis<Nome>` in `pipeline/template.html`, registrata in `VISUALS`, poi il tipo in `VISIVI`
dentro `lint.py` e una riga in questa tabella. Idee già pronte da fare quando arriverà la
notizia giusta: la resistenza del vetro, un chip che si scompone per core, la mappa dei
paesi di un lancio.

#### La vista Magazine — `citazione` e `editoriale`

Dal 2 novembre 2026 la scheda APPLE ha due vesti, e Mike passa dall'una all'altra con il
pulsante in testata (vedi *La vista Magazine* più sotto). La Magazine vuole due pezzi che la
Classica non mostra, e la corsa li scrive ogni mattina:

```json
"citazione": {"testo": "Con la magia di Siri AI, tutto si tiene in un modo che prima non eravamo in grado di offrire.",
              "chi": "Kaiann Drance", "dove": "vicepresidente marketing Home, Apple — a The Verge, 20 ottobre",
              "notizia": "homeview-sei-mesi-software",
              "contesto": "Perché HomeView esce con sei mesi di software indietro", "link": "…"},
"editoriale": {"titolo": "Le scatole sono pronte, l'intelligenza no",
               "testo": ["…", "…", "…"],
               "notizie": ["homeview-sei-mesi-software", "homepod-mini2-prova-pratica", "…"]}
```

- **`citazione`** — «L'ultima parola», la frase grande a metà del feed. Una persona con nome
  (Ternus, Gurman, Brownlee, un'analista, una recensora), mai «un utente»; una frase che
  cattura rispetto alla notizia e fa venire voglia di aprirla, entro 200 caratteri. Viene
  da una delle voci degli approfondimenti o dagli articoli letti, **nella lingua in cui è
  stata detta: mai tradotta** (Mike, 2 novembre 2026). Gurman in inglese, Galeazzi in italiano.
  **Mai una parafrasi** (15 novembre 2026: l'edizione è uscita senza `citazione`, l'app ha
  ripescato una voce che cominciava con «Parafrasi:» e l'ha messa lì in grande). Se manca, l'app
  ripesca solo una voce detta davvero; se non ce n'è nessuna, il riquadro quel giorno non esce.
  `notizia` è l'id della notizia in cui porta: al tocco l'app apre quell'approfondimento
  dritto sulle voci. `contesto` è la riga che lo dice («Perché HomeView…»).
- **`editoriale`** — «Il punto», il commento della redazione: lo scrive Claude, e l'app lo
  firma come commento. **Non è un riassunto**: collega fatti distinti e propone una chiave di
  lettura, partendo da una domanda e non da una tesi, con empatia e senza forzare conclusioni
  (11 novembre 2026, Mike: «meno cronaca, più osservazione»). Si scrive per chi legge, non dal
  banco del negozio. Titolo in graziato entro 70 caratteri, 2–3 paragrafi entro 650, `notizie` con gli id che
  collega (almeno due). Ogni fatto viene dall'edizione; l'opinione si dichiara come tale.
  Se l'edizione non ha un filo che valga un commento, non si scrive: meglio niente che un
  riempitivo.

Il lint avvisa se mancano e dà errore se puntano a notizie che non ci sono.

#### La plancia del mattino — `prossimo` e `borsa`

A destra della testata della Magazine ci sono tre riquadri (vedi *La plancia del mattino* più
sotto): il meteo di Milano, che l'app chiede da sola, e due che scrive la corsa.

```json
"prossimo": [{"titolo": "MacBook Pro", "data": "2026-11-06", "tipo": "lancio"},
             {"titolo": "HomeView", "data": "2026-11-13", "tipo": "lancio",
              "notizia": "homeview-sei-mesi-software"}],
"borsa": {"simbolo": "AAPL", "chiusura": 344.63, "variazione": -1.23, "data": "2026-10-30",
          "serie": [348.22, 347.73, 343.91, 347.1, 343.83, 348.91, 344.63], "fonte": "Yahoo Finance"}
```

- **`prossimo`**: il lancio o l'evento Apple **confermato** più vicino, con la data esatta — un
  prodotto che arriva nei negozi, un evento annunciato, un aggiornamento con la sua data. Mai
  un rumor: la plancia conta i giorni, e contarli verso una data che nessuno ha confermato
  sarebbe spacciarla per certa. **`titolo` è solo il nome**: il prodotto («MacBook Pro»,
  «HomeView») o l'evento («WWDC», «Keynote») — niente «Uscita», niente «in negozio», che
  fa credere a un paese (2 novembre 2026, Mike). Entro 14 caratteri, se no nel riquadro va a
  capo (il lint avvisa). `notizia` è l'id della notizia di oggi che ne parla (toccando il
  riquadro si apre), se c'è. **Il campo si porta avanti da un giorno all'altro**: la corsa
  riprende le voci di ieri, toglie quelle passate e aggiunge quelle nuove che l'edizione di
  oggi o l'archivio confermano (il MacBook Pro touch del 6 novembre stava nell'edizione del
  29 ottobre e il 2 novembre mancava: Mike se n'è accorto prima della corsa). Si scrivono
  tutte le date confermate in vista; l'app mostra la più vicina non ancora passata. Quando il
  riquadro cambia, il messaggio di chiusura lo dice in una riga, così Mike può correggere. Se
  non c'è niente di confermato in vista, il campo resta vuoto e il riquadro non esce.
- **`borsa`** la scrive lo script, dopo la scrittura e prima della pubblicazione:

```bash
python3 pipeline/borsa.py
```

  È la chiusura dell'ultima seduta conclusa di AAPL, con la variazione sul giorno prima e
  la curva degli ultimi sette giorni di borsa (Yahoo Finance). Non è un prezzo dal vivo, e la
  plancia lo dice («chiusura ven»). Se Yahoo non risponde lo script lo dice ed esce senza
  errore: il riquadro manca, la corsa no.
