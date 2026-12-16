<!-- Spostato da CLAUDE.md il 16 dicembre 2026 per risparmiare token: ogni passo di ogni agente rilegge CLAUDE.md. Il testo è identico all'originale. -->

# Le sezioni brevi: radar, discussioni, «Di cosa si parla», ripescaggio

Chi legge questo file: il cronista, e la regia se le scrive nel ripiego.

`radar`: **da 0 a 5 voci** brevi, ognuna con `id` (slug stabile, serve al voto) e
`topic` (l'unità su cui il radar impara). **Il radar è per quello che non ha una scheda
sua** (31 ottobre 2026, Mike: «se no è un mega doppione»): niente che spetti ad AI, GAMES
o SCIENZA. La robotica e i capitali dell'AI vanno nella scheda AI, Hubble in SCIENZA, i
videogiochi in GAMES. Al radar restano regole e antitrust, sicurezza e sorveglianza,
piattaforme e social, telecomunicazioni, energia, auto, e **dal 5 novembre 2026 l'hardware di
consumo** che fa concorrenza ad Apple (il Kindle nuovo contro l'iPad mini, i visori, le
cuffie): la scheda Tech non c'è più. In `data/radar_topics.json` i temi delle
altre schede hanno `"axis"` (`ai`, `games`, `spazio`) e stanno fuori dalla
rotazione; il lint dà errore su una voce con uno di quei temi, o con un link già presente
fra le voci AI o nelle rubriche dello stesso giorno. **Cinque è un tetto, non una quota**:
se oggi c'è materiale per due voci, sono due; se non ce n'è, il radar non esce. Mai
riempire. La composizione la propone `taste.py` (vedi *Il gusto*), e nell'app il radar
sta **in fondo**, dopo le discussioni.

```json
{"id": "pebble-ritorno", "topic": "hardware-indipendente",
 "title": "…", "note": "…", "link": "…", "source": "Tom's Hardware IT"}
```


#### La sezione social — `social`

Un blocco a parte, dopo il radar, per quello che si dice. Regole strette:

- **Non sono fatti.** Se una cosa vista lì diventa una notizia, va nel blocco `news` con
  la sua fonte vera, `tag: "RUMOR"` e `reliability: "bassa"`, non qui.
- **Si cita la discussione, non si spaccia per verificata.** "Un utente sostiene",
  "il thread più votato", "36 punti e 69 commenti": il segnale è la misura, non il merito.
- **Niente assistenza e niente vetrina.** `social.py` mette già da parte i post di
  supporto e le foto degli acquisti. Un guasto singolo non è mai una notizia; lo stesso
  guasto per giorni sì, e allora si verifica e diventa una notizia vera.
- 3–5 voci, mai di più. `origine: "nuovo"` segna quelle che le testate non hanno dato:
  nell'app prendono la pastiglia rossa.

Su **X** non c'è modo legittimo di raccogliere in automatico: niente RSS, niente API
gratuita, e raschiare le pagine viola le condizioni. Il percorso è manuale e funziona
bene: quando vedi un thread che conta, incolla il link in `data/social/manual.md` con
una riga di contesto, e al giro dopo entra nella raccolta come tutto il resto.


#### La sezione da lavoro — `banco`

Mike sta dietro il banco di un Apple Store. Metà delle domande che riceve non riguardano
Apple: riguardano quello che il cliente ha visto ieri sera in un video. Il pieghevole
Samsung, il Pixel, la cover che costa quanto il telefono. Questa sezione è materiale da
lavoro, non rassegna: **3–5 voci** fra recensioni, video e confronti della concorrenza.

```json
{"id": "fold8-mkbhd", "kind": "video", "topic": "pieghevoli",
 "title": "Galaxy Z Fold 8 alla prova: la luna di miele è finita",
 "orig": "Galaxy Z Fold 8 Review: Honeymoon's Over",
 "note": "Cosa dice il pezzo, due righe.",
 "perche": "È il video che ha visto il cliente che entra a chiedere del pieghevole.",
 "link": "…", "source": "MKBHD"}
```

**Il titolo è sempre in italiano**, anche quando la recensione o il video sono in inglese:
l'originale va in `orig`. Vale per tutto quello che scrive la regia (banco, radar, discussioni,
ripescaggio). L'8 novembre 2026 due voci del banco sono uscite col titolo inglese, perché
questo esempio ne aveva uno: ora il lint lo blocca come errore (`check_italiano`).

`kind` è `recensione` · `video` · `confronto` · `curiosità` · `guida`, e determina il
colore della pastiglia. **`perche` è la sezione**: senza quella riga è una recensione
qualsiasi, e il lint la respinge come errore.

**Nell'app la sezione si chiama «Di cosa si parla» e il foglietto giallo «La risposta»**
(8 novembre 2026, Mike: «Sul banco» non si capiva; nella barra di vetro è «Se ne parla»). Il
campo resta `perche`, ma da allora è **la risposta pronta da dare al cliente**, fra
virgolette, in seconda persona di cortesia, riparafrasata dall'articolo: «Sì, adesso lo fa
anche Google, in vista del suo Pixel Tag. Con iPhone e AirTag gli avvisi per gli oggetti
dimenticati ci sono già da tempo.» Non più il perché serve a te («È la domanda di chi ha
Android…»). **Solo i fatti dell'articolo**: se il pezzo non dice quali funzioni mancano, la
risposta non le elenca; niente procedure o rimedi che l'articolo non dà.

Il materiale arriva dal girone `banco` del file grezzo (`"tier": "banco"`): DDay.it,
HDblog, GSMArena, Android Authority e i due canali YouTube, Andrea Galeazzi e MKBHD.
I video si riconoscono dal link `youtube.com/watch`.

#### Il ripescaggio — `recap`

«Se te lo fossi perso»: **al massimo 2 voci** (31 ottobre 2026: Mike ha chiesto le
notizie che hanno fatto clamore negli ultimi 10 giorni, e due invece di tre «così meno
ridondante»). «Perso» ha due sensi, e si sceglie in quest'ordine:

1. **Le non date** — il senso di sempre. La rassegna guarda 26 ore e il perimetro Apple, ed
   è il suo buco: una cosa che esplode di martedì fuori perimetro non entra mai più. Questi
   candidati vengono prima, ma sono rari: fino a fine ottobre la sezione è rimasta vuota 28
   giorni su 30, perché quasi tutto quello che fa rumore lo abbiamo già dato.
2. **Le perse da te** — il senso letterale, «se *te* lo fossi perso». Notizie uscite in
   edizione fra 2 e 10 giorni fa, che hanno fatto rumore, e che Mike **non ha aperto**: lo
   dicono i segnali di lettura dell'app (gli stessi della taratura). Il rumore si misura su
   tre cose: testate che l'hanno raccontata (`verifica.testate`), seguiti sullo stesso filo
   nei giorni dopo, discussioni che l'hanno ripresa (il mucchio «eco» di `social.py`).

```bash
python3 pipeline/missed.py
```

Stampa i due mucchi: i candidati `COPERTURA` / `SOLO ONLINE` / `COMMENTO` (le non date) e
i `PERSA DA TE`, ciascuno con il suo `ref`. La scelta resta editoriale, e zero voci resta un
risultato onesto: se Mike ha aperto tutto quello che contava, non si riempie.

Una non data si scrive come sempre:

```json
{"id": "anthropic-open-weights", "when": "2026-07-27",
 "title": "…", "note": "3-4 righe: cos'era e perché ne hanno parlato tutti",
 "signal": "1.180 punti e 1.747 commenti su Hacker News",
 "link": "…", "source": "Anthropic"}
```

Una persa da te **rimanda all'originale** con `ref`, e `when` è la data di quell'edizione:

```json
{"id": "persa-iphone-duo-crepe", "when": "2026-10-24",
 "ref": {"date": "2026-10-24", "id": "iphone-duo-crepe-memo"},
 "title": "il titolo dell'originale", "note": "2-3 righe: cos'era e, se c'è, cosa è successo dopo",
 "signal": "7 testate, 2 seguiti nei giorni dopo", "link": "…", "source": "9to5Mac"}
```

Nell'app la voce con `ref` porta la riga «uscita qui il 24 ott» e il titolo **riapre la
notizia originale** al suo posto nell'archivio, invece di mandare fuori all'articolo. La nota
non riscrive la notizia: dice cos'era, e se il filo è andato avanti, cosa è successo dopo.

Il lint: più di 2 voci è un errore; sotto i 2 giorni non è un ripescaggio ma la rassegna di
ieri (errore); oltre i 10 giorni è un avviso. Per le non date un link già uscito resta un
errore — svuoterebbe la sezione del suo senso. Per le perse da te il `ref` deve trovare la
notizia originale nell'archivio.

`signal` è obbligatorio ed è la misura, non il giudizio.

