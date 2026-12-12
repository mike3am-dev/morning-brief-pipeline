<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

#### Le schede GAMES e SCIENZA, e la sezione GTA VI

Dal 5 novembre 2026 la barra è **APPLE · AI · GAMES · SCIENZA** (Mike: «niente tech»; Spazio
è diventata Scienza lo stesso giorno: «ci mettiamo dentro tutto»). Il piano è
`docs/schede/proposta-2026-11-05.md`, le fonti `docs/schede/fonti-2026-11-05.md`. Le due schede
**non le scrive Claude**: le sceglie uno script, che parte in background mentre tu scrivi
l'edizione, e subito dopo lo stesso processo prepara il dossier di GTA VI.

```bash
nohup sh -c "python3 pipeline/rubriche.py; python3 pipeline/schede.py > /tmp/schede.log 2>&1; python3 pipeline/gta.py > /tmp/gta.log 2>&1" > /tmp/rubriche.log 2>&1 &
```

`rubriche.py` legge i gironi `games` e `spazio` del grezzo, toglie offerte e rumore, raggruppa
lo stesso fatto detto da più testate, dà un punteggio e sceglie; Gemini traduce i titoli e
scrive la riga di sintesi (solo dal sommario del feed). Scrive `data/rubriche/<giorno>.json`.
Prima delle immagini: `python3 pipeline/rubriche.py --merge` le ricopia nell'edizione (e
`push.py` lo rifà da solo), insieme alla sezione GTA VI se l'agente l'ha già scritta.

**Chi scrive la prosa: Opus** (5 novembre 2026, Mike: «basta che la prosa sia stesa da Opus,
che come scrive mi piace molto»). Lo script sceglie una **rosa** di candidati per scheda (fino
a 18, `candidati` nel file del giorno); `pipeline/schede.py` apre tutti gli articoli in un colpo
solo e prepara `/tmp/corsa/schede-dossier.txt`; l'agente **`schede`** (Opus,
`.claude/agents/schede.md`) sceglie fino a dieci voci per scheda, unisce i doppioni anche fra
lingue (`anche`: lo stesso telescopio dal NYT e dall'ANSA), e scrive titolo e riga in italiano
dall'articolo, con il dato che conta. Scrive **solo** `data/rubriche/<giorno>-scritte.json`;
`rubriche.merge` compone l'edizione da lì, prendendo dal candidato link, testata, ore e foto
(`scritta: "opus"` sulla voce). Gira in background in parallelo al redattore, con dieci minuti;
se non consegna, restano la scelta dello script e i titoli di Gemini, che è il ripiego.

**La traduzione** (5 novembre 2026: dal 4 Gemini risponde spesso 503, e i titoli uscivano in
inglese senza che nessuno se ne accorgesse). Una chiamata per scheda, in parallelo, con lo
schema della risposta imposto, 40 secondi a tentativo e **3 minuti in tutto**: si gira fra i
modelli finché non scade il tetto. L'esito resta nel file, `_traduzione: {games: {esito,
modello, voci, tradotte}, …}` (il log in `/tmp` sparisce con la sessione cloud). Un titolo
tradotto porta sempre `orig`, anche se uguale; senza, `lint.py` dà un **avviso** in maiuscolo
(non un errore: un errore fermerebbe la pubblicazione, e l'edizione esce comunque) (le voci da
fonti italiane portano `lingua: "it"` e non si traducono). `chiudi.py prepara` rilancia
`rubriche.py --traduci`, che rifà solo le traduzioni mancanti, e rilancia tutto `rubriche.py`
solo davanti a un `Traceback` vero (prima prendeva per crash anche «HTTP Error 503» e perdeva
fino a 7 minuti).

**Lo stesso fatto** si riconosce anche quando i titoli si somigliano poco: due titoli vanno
insieme se condividono un **nome raro del giorno** (meno del 3% dei titoli del grezzo, scritto
con la maiuscola a metà frase nei titoli in minuscolo: «Laufey», non «Update»; le case e le
piattaforme in `MARCHI` non contano) più un po' di somiglianza. I gruppi si fanno per catena, e
le testate si contano su tutto il grezzo, non solo sul girone della scheda. Le voci di **Google
News** arrivano come «Titolo - Testata»: la testata vera diventa la fonte (così conta come una
testata in più) e la voce prende un punto e mezzo, perché Google le ordina per quanto girano.

Le regole di Mike, che valgono per tutte e due:

- **Una decina di voci, non di più.** Tetto 10 per Games (GTA VI a parte) e 10 per Scienza.
- **Mai riempire.** Se le voci buone sono tre, sono tre. Se sono due, la terza viene «Dalla
  settimana» (era «Ti sei perso», e si confondeva con «Se te lo fossi perso» della scheda
  APPLE): la cosa più calda dei giorni scorsi non ancora uscita. Una scheda vuota («oggi
  niente che valga la tua attenzione») è un risultato onesto.
- **Al massimo due storie «di cui parlano tutti da giorni».** Il resto dev'essere nuovo.
- **Games**: almeno quattro voci PlayStation quando ci sono, il resto generico (Nintendo, le
  grandi case, le fiere, gli eventi); nell'app due gruppi, «PlayStation» e «Il resto». Le
  offerte travestite («for Less Than $7», «Try … Now») sono rumore, i titoli a domanda o in
  prima persona sono opinione (−3).
- **Scienza**: «una rivista che mette dentro un po' di tutto» — notizie, scoperte recenti, le
  cose di cui parlano tutti: dalla fisica dei motori all'analisi meteorologica di un
  incidente aereo, dalla medicina alla nutrizione. **Mai «lo sapevi che».** L'AI resta nella
  sua scheda (OpenAI che risolve problemi di matematica è AI). Ogni voce porta la
  `disciplina` (spazio, medicina, fisica, terra, tecnica, storia, natura) come occhiello, e non
  ce ne sono più di tre per disciplina né più di due per testata. La politica (midterm,
  elezioni, amministrazione) scende di 8 punti, gli affari della sanità di 4, i premi e le
  nomine di 3,5, i pezzi a pagamento di STAT di 3.
- Titolo in italiano, originale in piccolo sotto. Le prime tre voci hanno la foto
  (`images.py`), le altre sono schede brevi di solo testo.

**GTA VI** (5 novembre 2026, Mike: «voglio ogni giorno ciò che scovi in rete, specialmente da
Reddit, X, forum utenti… ufficiale e non, chicche, curiosità — la radio di The Weeknd per
esempio»). Una sezione tematizzata in cima alla scheda Games, coi colori di Vice City, che non
compone lo script ma **un agente su Opus che fa solo quello**, `.claude/agents/gta.md`, con la
qualità come priorità. `pipeline/gta.py` gli prepara il dossier (`/tmp/corsa/gta-dossier.txt`,
completo in `data/gta/<giorno>.json`): r/GTA6 (top del giorno, della settimana, novità, in
fila con una pausa perché Reddit risponde 429), r/GTA filtrato, i post su X linkati aperti
con fxtwitter, il canale YouTube di Rockstar, le notizie GTA trovate da `rubriche.py`, gli
appunti di Mike, lo storico dei 14 giorni. Il resto — X, GTAForums (dietro Cloudflare),
ResetEra — l'agente lo cerca dal web. Scrive **solo** `data/gta/<giorno>-sezione.json`, mai
l'edizione (la stanno scrivendo il redattore e la regia): la ricopia `rubriche.merge`, in
`chiudi.py prepara` se l'agente ha già finito, in `chiudi.py fine` (con le foto) se arriva
dopo. Gira in background in parallelo al redattore, con dieci minuti: non è mai sul percorso
critico, e l'edizione esce anche senza. Dall'uscita del gioco (19 novembre 2026, da
riverificare ogni giorno) la sezione racconta anche cosa dicono i giocatori.

```json
"gta": {"uscita": "2026-11-19", "sintesi": "il tema del giorno nella rete",
        "voci": [{"id": "gta-…", "tipo": "scoperta", "title": "…", "nota": "…",
                  "citazione": "…", "citazione_lingua": "en", "fonte": "r/GTA6",
                  "link": "…", "segnale": "4.200 voti su r/GTA6", "affidabilita": "voce"}]}
```

**Niente spoiler** (26 novembre 2026, Mike: «se non avessi finito il primo capitolo mi avrebbe
rovinato la sorpresa»): mai la storia, le missioni (nomi compresi), i finali, i segreti e le scene
nascoste, le guide. La regola è in testa a `.claude/agents/gta.md`; `pipeline/spoiler.py` toglie da
solo, in `rubriche.merge`, ogni voce che ne parla (sezione GTA, notizie GTA di riserva, voci di Games
su GTA), e il lint lo dà come errore (`check_spoiler_gta`). Nel dubbio, fuori.

`tipo` ∈ `ufficiale` · `scoperta` · `curiosita` · `leak` · `reazione` · `notizia`;
`affidabilita` ∈ `confermato` · `voce` · `da verificare`. Da 3 a 8 voci; il lint dà errore
oltre le 8 e su tipi sconosciuti, e avvisa su un link già uscito nei 14 giorni prima. Se l'agente non ha
girato, l'app mostra come ripiego le notizie GTA che `rubriche.py` ha trovato
(`gta_notizie`).

**Nella Magazine** (5 novembre 2026) le due schede hanno la grammatica delle notizie Apple
(`renderRubricaMag` in `pipeline/template.html`). **Niente testatina né data in cima** (5
novembre 2026, Mike: «siamo già dentro, è una ripetizione»): la scheda parte come Apple. In
Games prima la sezione GTA VI (`renderGta`: sfondo da tramonto di Vice City, «GTA VI» col VI in sfumatura
gialla-arancio-rosa, il conto alla rovescia turchese, ogni voce con il filo del colore del suo
tipo); poi «In apertura» con la prima voce grande, due affiancate, i gruppi in schede brevi,
«Dalla settimana».
Ogni scheda: testata, disciplina (in Scienza), titolo, la riga, l'originale in corsivo, il
piede con il tempo, quanto gira e la stellina. Il tocco apre l'articolo (segnali `o` e `l`).

**Le chicche delle schede** (5 novembre 2026). Mike: «mi fa impazzire il radar che si muove da
solo, i post-it che svolazzano, la citazione che si scrive come una macchina da scrivere». Il
reparto creativo (tre agenti, uno per scheda) ha proposto otto idee ciascuno
(`docs/schede/chicche-2026-11-05/`), e Mike ne ha scelte tredici. Sono oggetti veri che si
comportano da oggetti veri e **portano un'informazione**; partono una volta, quando arrivano
(`alArrivo`, che usa `Motion.seen`), e con «Riduci movimento» mostrano subito lo stato finale.
**Ognuna esce solo se ci sono i dati**: i campi li scrivono gli agenti che leggono già gli
articoli, solo se l'articolo li dà.

| Scheda | Chicca | Cosa fa | Dati (chi li scrive) |
|---|---|---|---|
| AI | Tabellone Solari | nel fronte, le palette girano dal modello di prima al nuovo; il lucchetto si apre sui pesi aperti | `modello` (agente `ai`) |
| AI | Il conto | la parte e il tutto in un campo di 200 pallini, quelli accesi in rosso | `conto: {parte, tutto, etichetta, fonte}`, una voce al giorno (`ai`) |
| AI | Il cursore che lavora | nel foglietto «Prova» una freccia clicca e spunta i passi | `passi` sul LAB (`ai`) |
| Games | In caricamento | una barra per gioco atteso, dall'annuncio all'uscita; una tacca rossa per rinvio | registro `data/games/attese.json` (`pipeline/attese.py`), aggiornato da `attese` nelle scritte di `schede` |
| Games | I quattro tasti | ✕ uscita · ○ rinvio · △ rumor · □ affari, premuti quando arrivano | `tasto` (`rubriche.py` dal titolo, `schede` corregge) |
| Games | Questa settimana esce | lunedì–domenica, i giorni passati barrati | `settimana` nelle scritte di `schede`, solo se un articolo elenca le uscite |
| Games | Il verdetto | un pallino per recensione sulla riga 0–10, e la media | `verdetto`, solo con 3 voti dichiarati (schema.org nelle pagine, letti da `schede.py`) |
| GTA VI | Le tappe del lancio | la striscia turchese, la tappa di oggi rosa che si accende | `gta.tappe` (agente `gta`), solo date verificate |
| GTA VI | Il registro dei problemi | dall'uscita: segnalato, riconosciuto, corretto | `gta.problemi` (`gta`) |
| Scienza | Il cilindro della prova | il liquido sale fino alla tacca della prova, con rivista e campione | `prova: {livello, rivista, campione}` (`schede`) |

**Tolte la sera stessa** (Mike, 5 novembre 2026): in Scienza la tavola delle discipline, la scala
delle cose e la carota del tempo («inutili»: resta solo la provetta accanto alla notizia); in AI la
settimana dei laboratori a cubetti sotto il fronte («incomprensibile»: restano i modelli con le
settimane in carica). Le foto delle schede si prendono a 800 pixel, e una foto più stretta di 640
all'origine non entra (`MIN_SCHEDE` in `images.py`): le foto AI erano miniature da 240 tirate a
tutta larghezza, «sgranatissime».

Il lint controlla i valori ammessi (`check_chicche`) con avvisi: un valore che l'app non
conosce non si disegna, e non vale la pena di fermare la pubblicazione. Il codice è nel blocco «LE CHICCHE DELLE
SCHEDE» di `pipeline/template.html`.

I pesi stanno in `pipeline/rubriche.py` (`RUBRICHE`): si ritoccano lì, guardando
`rubriche.py --dry --debug`. Un redattore Claude per rubrica, dopo la pubblicazione, è
l'evoluzione prevista: sceglie le top 3 e scrive il «perché apri». I segnali di lettura di
Mike (vedi *Il gusto*) dicono col tempo quali fonti e quali rubriche apre davvero.
