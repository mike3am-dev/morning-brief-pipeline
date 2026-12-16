<!-- Spostato da CLAUDE.md il 16 dicembre 2026 per risparmiare token: ogni passo di ogni agente rilegge CLAUDE.md. Il testo è identico all'originale. -->

# Le notizie: selezione, scrittura, campi, verifica

Chi legge questo file: il lettore, il redattore, il revisore, e la regia se scrive le notizie nel ripiego.

### 2. Selezione e scrittura

Prima di scrivere, guarda cosa è rimasto aperto dalle edizioni precedenti:

```bash
python3 pipeline/threads.py list && python3 pipeline/claims.py open --due 30 && python3 pipeline/facts.py moving
python3 pipeline/missed.py
```

Le storie in corso, le previsioni che stanno per scadere, i numeri che si sono mossi.
Se una notizia di oggi continua un filo, chiude una previsione o rivede una stima, va
detto: è il motivo per cui esistono.

Poi la memoria vera e propria — cosa del grezzo di oggi abbiamo già raccontato:

```bash
python3 pipeline/threads.py recall --raw
```

Per ogni articolo che somiglia a una voce uscita nei 14 giorni prima (notizie **e**
sezione AI) stampa le due righe affiancate. Per ognuna si sceglie: **doppione** (si
scarta) o **seguito** (stesso `thread`, e nel testo si dice cosa è cambiato: «ieri
presentato, oggi le prime prove»). Lo stesso link già uscito il lint lo blocca comunque. L'ultimo comando propone i candidati per «Se te lo
fossi perso» (vedi *Il ripescaggio*): le non date e le perse da te, al massimo due in
edizione.

**«STESSO LINK» non sempre vuol dire lo stesso indirizzo.** Il punteggio arriva a 1.0 anche
quando due titoli condividono solo due nomi propri (es. «iPhone», «Duo») e nient'altro: è una
scorciatoia del confronto fra lingue (titolo grezzo in inglese, voce già scritta in italiano),
non un errore da andare a capire nel codice ogni volta. Se i due articoli raccontano fatti
diversi, è un falso positivo: trattalo come tale e vai avanti, non serve ripercorrere
`common.similarity` per confermarlo.


Poi guarda cosa hanno detto i pollici, che è il modo in cui la selezione si tara:

```bash
python3 pipeline/taste.py
```

Stampa i declassamenti attivi e le cinque caselle del radar di oggi (vedi *Il gusto*).

Leggi il file grezzo. Per le 8–12 notizie più importanti scarica l'articolo completo
(`curl -sL` + strip dei tag) per avere dettagli e citazioni verificabili: **non scrivere
descrizioni basandoti solo sull'abstract RSS**. **Scarica tutti gli articoli in un solo
comando** (un ciclo bash con i `curl` lanciati in background e un `wait` finale, o `xargs -P`),
non uno alla volta in chiamate separate: leggerli uno dopo l'altro, in sequenza, è il modo più
lento di passare questa fase — il 2 ottobre 2026 ci sono voluti da soli una ventina di minuti.

#### Quanto gira, e più racconti per notizia — `eco.py`

**Il 2 novembre 2026 Mike ha detto la cosa giusta**: «tu apri 9to5Mac e mi schiaffi dentro
le notizie; io ne leggo una decina "riportate da una testata" e hai finito il compitino».
Era vero. Dodici notizie su tredici erano riscritte da un articolo solo, e «una testata
sola» voleva dire «una sola fra le sette che leggiamo»: la modalità telecamera di HomeView,
data da The Verge come voce isolata, alle 6 del mattino l'avevano già scritta una dozzina di
siti (il primo un sito francese, poi iClarified, AppleInsider, Digital Trends) e a
mezzogiorno erano venticinque. Il software vecchio di HomeView, «di MacRumors», MacRumors
l'aveva preso da AppleDB. Quindi, subito dopo la raccolta:

```bash
python3 pipeline/eco.py
```

Per ogni notizia Apple del grezzo chiede a Google News e Bing News (senza chiave) chi altro
l'ha scritta negli ultimi tre giorni, e stampa le notizie **ordinate per quanto girano**:
quante testate, nostre e no; chi l'ha data per prima, con l'ora; gli articoli da leggere
oltre al nostro. È un segnale di selezione: una notizia ripresa da venti siti non sta al
rank 10, e una che sta solo da noi va detta come tale («lo scrive solo MacRumors»).

Scelte le notizie, **si leggono tutte insieme in un comando solo**:

```bash
python3 pipeline/eco.py --leggi "titolo o link del grezzo" "altro titolo" ...
```

scarica in parallelo il nostro articolo e quelli da leggere e ne stampa il testo, notizia per
notizia (va fatto nel sottoagente di lettura: è tanto testo). Le regole della stesura:

- **Mai una notizia riscritta da un articolo solo quando ce ne sono altri.** Le prime cinque
  si scrivono da almeno tre racconti di testate diverse, le altre da almeno due quando
  `eco.py` ne trova. La descrizione mette insieme quello che ciascuno aggiunge — il dato che
  ha uno solo, la dichiarazione raccolta da un altro, il dettaglio che contraddice — e
  `sources` elenca le testate **lette davvero**, gli altri link in `extra_links`.
- **All'origine, non alla ripresa.** Se l'articolo dice da dove l'ha preso (AppleDB, un
  codice trovato da Aaron Perris, Gurman), è quella la fonte da nominare e, se si apre, da
  leggere.
- **Una stesura nostra, non una traduzione.** L'ordine dei fatti, l'attacco e il contesto
  sono nostri; si traduce solo quello che va fra virgolette.

`verify.py` poi rifà il conto dentro l'edizione: `verifica.testate` sono **tutte** le testate
(quelle che l'app mostra in «quanto gira»), `lette` quelle delle nostre, `web` quelle trovate
fuori, e `primo` è chi l'ha data per primo fra tutte — ma non un'anteprima («What analysts
expect from Apple's Q4»: il 3 novembre 2026 faceva scrivere «2 giorni fa» su conti usciti la sera
prima), e non una testata trovata fuori più di 36 ore prima di tutte le nostre (`ANTICIPO` in
`verify.py`). Le risposte restano in
`data/eco/<giorno>.json`: la seconda corsa non rifà le domande.


Poi scrivi `data/briefs/YYYY-MM-DD.json` seguendo esattamente lo schema di
`data/briefs/2026-08-08.json`. **Scrivi `sintesi`, `descrizione` e i campi
dell'`approfondimento` già dentro le misure che `lint.py` controlla** (vedi le tabelle
`SINTESI_MAX`/`DEEP_MAX` in `pipeline/lint.py`: sintesi ≤200 caratteri nelle notizie e ≤190
nell'AI, `punto` ≤300, ogni paragrafo di `sotto` ≤650, ogni `tappa`/voce di `dopo` ≤90) —
contare i caratteri mentre scrivi costa niente, riscrivere tutto dopo un giro di lint costa un
passaggio intero. Il lint resta il collaudo finale, non la prima bozza. Regole editoriali:

- **Perimetro**: Apple al centro. Ammesso il contorno che la tocca da vicino (rivali diretti,
  AI, chip, regolamentazione UE/USA), da tenere però in coda o nel blocco `radar`. Il
  materiale dei gironi `ai` e `banco` **non entra fra le notizie**: ha le sue sezioni, e ci
  finisce solo se tocca Apple direttamente (un accordo Apple-Gemini è una notizia, il
  lancio di un modello no).
- **15–20 notizie** in `news`, ordinate per importanza reale (rank 1 = la più rilevante).
- **Niente duplicati**: se più testate coprono lo stesso fatto, un solo blocco con `sources`
  multiple e gli altri URL in `extra_links`.
- **Top 3**: una riga secca ciascuna, stile headline.
- **Intro**: 3–4 righe sul quadro della giornata, non un riassunto delle notizie.
- **Sintesi**: una riga. **Descrizione**: 3–4 righe con dati concreti, virgolette dove ci sono
  dichiarazioni, contesto utile.
- **Tono**: giornalistico, asciutto, tipo Bloomberg. Niente hype, niente entusiasmo da creator.
- **Le linee editoriali: `docs/stile/linee-editoriali.md`** (11 novembre 2026, Mike, dopo aver
  riscritto a mano otto pezzi: «non vogliamo un testo che sembri scritto bene, vogliamo un testo
  che sembri scritto da un giornalista bravo»). Valgono per tutto il progetto: redattore,
  revisore, agenti `ai`, `schede`, `gta`, e la regia quando scrive radar, discussioni e
  ripescaggio. In breve: scrivere come una persona (niente contrapposizioni in serie, frasi
  simmetriche, formule da AI, chiuse a effetto); ogni frase si guadagna il posto; gerarchia
  delle informazioni; chiarezza prima della terminologia, senza calchi; raccontare, non
  compilare; registro diverso per notizia, approfondimento, commento e voce breve; non
  inventare intenzioni o conseguenze. Il lettore è chi usa i prodotti: mai «al banco» nella
  prosa, che resta solo nella sezione «Di cosa si parla».
- **Due mani** (dall'11 novembre 2026): il redattore scrive, il **revisore**
  (`.claude/agents/revisore.md`, Opus) rilegge e corregge le parole secondo le linee, mai i
  fatti. `pipeline/revisione.py prima` fotografa i testi, `controlla` ripristina i campi
  protetti, segnala i numeri comparsi e le formule vietate rimaste. La `descrizione` può avere
  più paragrafi separati da una riga vuota, fino a 1.100 caratteri.
- **Gli accenti sono accenti**: «metà», «già», «perché», «è» — mai «meta'», «gia'», «perche'».
  Il 2 novembre 2026 l'edizione è uscita con gli apostrofi al posto degli accenti, apertura
  compresa. Il lint lo blocca come errore; `python3 pipeline/accenti.py --fix` corregge.
- **Non inventare nulla.** Se un dato non è nell'articolo, non va nel brief.

Campo `origine`: **il riferimento supremo** della notizia — chi l'ha detta o dichiarata per
primo, in un nome solo: «Bloomberg» (Gurman), «Apple», «AppleDB», «Digital Chat Station»,
«Reddit» se l'ha trovata un utente, «The Verge» se è la sua prova. Non chi l'ha ripresa: si
leggono più testate per scrivere (vedi *eco.py*), ma da dove viene la notizia è una cosa sola
(2 novembre 2026, Mike: «se è 9to5Mac via The Verge, mettiamo The Verge direttamente»). Nella
Magazine è la testata in cima alla scheda, senza «via»; nella notizia aperta «All'origine:»
quando è diversa dalla testata che si legge. La decide la corsa, non `verify.py`, che sbaglia
quando un articolo linka un'altra testata per contesto (la prova di HomePod mini 2 di The
Verge risultava «via 9to5Mac»). Il lint avvisa se manca.

Campo `reparto`: l'argomento in una parola, uno fra `Mac` · `iPhone` · `iPad` · `Watch` ·
`Casa` · `Servizi` · `Software` · `Mercato` · `Regole` · `Azienda` · `Eventi` · `Accessori` ·
`AI`. Nella lista del Duo sta sopra il titolo e dice che notizia aspettarsi (vedi
*L'impaginato del Duo*); il lint avvisa se manca. `category` resta, libero, per la taratura.

Campo `tag` (determina il colore della pastiglia):
`CONFERMATO` (blu) · `RUMOR` (giallo) · `DATI` (arancio) · `ANALISI` / `OPINIONE` (rosso) ·
`CONTORNO` / `CONTESTO` / `SERVIZIO` (nero).

Campo `reliability`: `alta` | `media` | `bassa`, con `reliability_note` che spiega **perché**.
La nota **non si mostra più nell'app** (1 novembre 2026: Mike non la leggeva): resta
nell'edizione, perché serve a te e alle pagelle.

| Fonte | Affidabilità |
|---|---|
| Documenti ufficiali, atti giudiziari, newsroom Apple | alta |
| Gurman (Bloomberg), Kuo, Ross Young, Counterpoint, IDC | alta |
| Digitimes, ETNews, catena di fornitura anonima | media |
| Leaker Weibo/X senza track record, Reddit, forum | bassa |

Rumor e gossip **si includono**, ma sempre marcati con `tag: "RUMOR"` e una nota sulla fonte.


#### Le pastiglie della notizia

Una riga sola: il **tag**, e sui soli `RUMOR` **tre pallini** per l'affidabilità (blu alta,
gialli media, rossi bassa). Su una notizia confermata «affidabilità alta» è ovvio. Categoria
e «14ª puntata di 14» non si mostrano più: erano scritte in più (30 settembre 2026). I campi
restano nell'edizione, perché servono a `taste.py` e alla memoria. Chi ha l'approfondimento
porta la pastiglia gialla *approfondita*.

#### Il filo — `thread`

La scheda «Fili» **non esiste più** dal 6 settembre 2026 (Mike non la guardava; al suo
posto c'è la scheda AI). Il campo resta, e serve *dentro* la notizia: la pastiglia
«3ª puntata di 5» porta alla puntata precedente. Se la notizia è una puntata di una storia
che va avanti nel tempo, aggiungi lo slug del filo:

```json
"thread": "silicio-mac"
```

I fili esistenti sono in `data/threads.json` (slug, etichetta, nota). Per capire a quale
agganciare le notizie di oggi:

```bash
python3 pipeline/threads.py suggest
```

**Il filo vale anche per le voci AI**, con lo stesso campo e lo stesso registro, e può
attraversare le due sezioni: Muse di Meta è nata nella scheda AI ed è arrivata fra le
notizie quando Bank of America l'ha messa fra i rischi per Apple (filo
`agenti-personali`). Nella scheda AI la voce che ha una puntata precedente porta la riga
«Segue · 2 giorni fa — …», che tocca e porta lì. È la memoria che mancava alla sezione:
fino al 30 settembre 2026 si svegliava ogni mattina senza ricordi.

È solo una proposta per somiglianza: la decisione è editoriale. Un filo nuovo si apre
scrivendo uno slug che non esiste ancora — `threads.py sync` lo registra con
un'etichetta provvisoria, che poi va corretta a mano in `data/threads.json`. Meglio
pochi fili larghi e duraturi che tanti fili da una puntata sola.

#### La previsione — `claim` e `resolves`

Ogni rumor sostiene che succederà qualcosa. Scritta per esteso, prima o poi si può
verificare. **Ogni notizia con `tag: "RUMOR"` deve avere un `claim`**, e possono averlo
anche le altre quando contengono una previsione datata:

```json
"claim": {
  "id": "m6-pro-autunno",
  "text": "In autunno arriva un MacBook Pro con chip M6 Pro",
  "source": "9to5Mac",
  "horizon": "2026-11-30"
}
```

`text` deve essere **falsificabile**: una cosa che a una certa data o è successa o no.
Niente "Apple lavora a…". `horizon` è la data entro cui si saprà. `source` è chi l'ha
detta, non chi l'ha ripresa: se Macitynet riporta Gurman, la fonte è Gurman.

Quando una notizia chiude una previsione aperta, glielo si dice addosso:

```json
"resolves": [
  {"claim": "m6-pro-autunno", "verdict": "smentito",
   "note": "Gurman: M6 Pro e Max cancellati, si passa direttamente all'M7."}
]
```

Verdetti: `confermato` · `parziale` · `smentito`. Una previsione il cui `horizon` passa
senza che nessuno l'abbia chiusa diventa da sola `scaduta`, e nelle pagelle pesa come
un errore. In alternativa al campo scritto a mano:

```bash
python3 pipeline/claims.py resolve m6-pro-autunno smentito --story m7-accelerazione --note "..."
```

Fili e previsioni **vivono dentro le edizioni**, non in una tabella a parte: viaggiano
da soli con `push.py`, senza bisogno di query aggiuntive dall'app.

#### I rilasci Apple — `novita`

Quando Apple rilascia un sistema (iOS, iPadOS, macOS, watchOS, tvOS, visionOS; beta o finale),
Mike vuole sapere **tutto** quello che cambia, non quattro notizie sparse (5 novembre 2026). Il
rilascio arriva nel grezzo dal feed «Apple Developer Releases» (girone `primaria`). Allora una
notizia fra le prime cinque — **l'apertura** se è un x.y finale o una beta 1 — racconta il
rilascio con l'elenco **completo** delle novità:

```json
"novita": [{"sistema": "iOS 27.3 beta 1", "area": "Fotocamera", "cosa": "Modalità notte nei video 4K",
            "dettaglio": "Facoltativo: dove si trova, cosa comporta", "fonte": "MacRumors", "link": "…"}]
```

- Si raccoglie da **tutte** le testate che hanno trovato novità (9to5Mac, MacRumors, iSpazio,
  Macitynet, AppleInsider…), lette per intero dal sottoagente di lettura: una voce per novità,
  senza doppioni, con la fonte di chi l'ha trovata.
- Le beta successive e i giorni dopo aggiungono **solo le novità nuove**, come seguito sullo
  stesso filo del rilascio. Le novità grosse possono avere anche la loro notizia, ma l'elenco
  completo c'è sempre.
- Misure: `cosa` ≤ 120, `dettaglio` ≤ 220, `link` sempre. Il lint le controlla, e **avvisa** se
  nel grezzo c'è un rilascio uscito nella finestra e nessuna delle prime cinque ha `novita`.

Nell'app è il blocco «Tutte le novità» dentro la notizia aperta, fra la descrizione e
l'approfondimento: il numero grande, un pallino per sistema, poi per sistema e per area una
riga a voce; oltre le dodici se ne vedono otto e il resto sta dietro «Mostra tutte». Sulla
scheda della Magazine il piede dice «N novità».

#### I numeri — `facts`

Quasi tutto in questo mestiere è un numero che qualcuno rivede: un prezzo stimato, una
data d'uscita, una quota di mercato. Preso una volta è un dettaglio, seguito nel tempo
è una deriva — e la deriva è spesso la notizia vera. Quando una notizia porta un numero
che vale la pena seguire, si scrive:

```json
"facts": [
  {"key": "iphone18-pro-prezzo", "value": 1299, "unit": "USD",
   "kind": "stima", "source": "9to5Mac (stime di analisti)"}
]
```

`value` è un numero o una data ISO. `kind` è `dato` (è successo, è misurato, è a
listino) oppure `stima` (qualcuno prevede che sarà così) — **non confonderli mai**:
tutto il senso della serie sta nel distinguere il previsto dall'accaduto.

Etichetta e unità stanno una volta sola in `data/facts.json`; `facts.py sync` le
ricopia dentro le letture. Se una metrica non esiste ancora, la chiave nuova la crea —
poi l'etichetta va corretta a mano nel registro.

Regole: la stessa metrica sempre con la **stessa chiave e la stessa unità**, altrimenti
non è una serie. Un valore va scritto solo se è nell'articolo. Se la fonte dà una
forchetta ("fra 1.299 e 1.399"), si registra l'estremo basso e la forchetta si racconta
nella descrizione.

Nell'app le serie compaiono dentro la notizia e, raggruppate, dentro il filo.

#### Le pagelle — strumento tuo, non dell'app

Il conto di chi ci prende **non compare nella rassegna**: nessuno vuole leggere una
classifica delle fonti a colazione. Serve a te, prima di scrivere, per decidere che
`reliability` mettere:

```bash
python3 pipeline/claims.py score
```

Se una fonte ha un tasso basso su un campione decente, il suo prossimo rumor non è
`alta` per definizione, per quanto blasonata sia — la tabella in cima a questo file è il
punto di partenza, le pagelle la correggono con i fatti. Nell'app resta solo la parte
che è notizia: sulla vecchia notizia compare "Come è andata a finire". "Chiude una
previsione" sulla notizia nuova non si mostra più (1 novembre 2026: Mike la saltava), ma
`resolves` si scrive come sempre: chiude la previsione nei dati.


#### La verifica — `verifica`

Cinque siti che scrivono la stessa cosa sembrano cinque conferme. Quasi mai lo sono: se
9to5Mac, MacRumors, iSpazio e Macitynet citano tutti Gurman, la fonte è **una** e le altre
sono riprese. Scrivere «ripresi e confermati da 9to5Mac, iSpazio e Macitynet» — è
successo, nella nota della notizia d'apertura del 30 settembre 2026 — è esattamente
l'errore da non fare.

Scritta l'edizione, prima del collaudo:

```bash
python3 pipeline/verify.py
```

Per ogni notizia mette insieme gli articoli che la raccontano (link, `extra_links`, e quelli
del grezzo che somigliano), li apre e cerca **da dove dicono di averla presa**: i link nel
testo verso una testata d'origine (bloomberg.com, theinformation.com…), le attribuzioni
scritte («secondo Mark Gurman», «according to The Elec»), i comunicati della newsroom
Apple di questo mese o del precedente, le dichiarazioni di un portavoce. Poi scrive nella
notizia:

```json
"verifica": {"testate": 4, "origini": ["Bloomberg"], "ufficiale": false,
             "riprese": 2, "senza_fonte": 2, "il": "2026-09-30"}
```

e stampa le notizie da riguardare. Gli avvisi scattano **solo su prove positive**:
- `CONFERMATO` quando la catena porta a un'esclusiva sola (Bloomberg, The Information,
  un leaker su X…) e nessuna parola di Apple → autorevole, ma è un `RUMOR` ad affidabilità alta;
- `RUMOR` quando una testata riporta un comunicato o un portavoce di Apple → forse non lo è più;
- `RUMOR` ad affidabilità alta senza che nessuno dica da chi viene;
- `RUMOR` con due esclusive indipendenti → l'affidabilità può salire.

Una testata che non cita nessuno **non è sospetta**: spesso è la fonte di se stessa (ha
provato la beta, era in sala). Per questo «origine non dichiarata» non fa scattare niente
e nell'app non compare.

**Nell'app, «quanto gira»** (1 novembre 2026). In fondo alla notizia non c'è più l'elenco
dei nomi delle testate né i titoli dei link in più: Mike non li leggeva. Vuole capire la
**rarità** — una voce sola, una speculazione, o una cosa ripresa da tutti — e **chi l'ha
detta per primo**. Quindi: dieci pallini, tanti accesi quante le testate (`testate`), una
riga che lo dice a parole («Una testata sola», «Ripresa da 5 testate», «Ne parlano tutti»,
«C'è la parola di Apple»), sotto l'origine se c'è («All'origine: Bloomberg», «Fonti
indipendenti: …») e altrimenti **chi l'ha data per primo** fra le nostre testate
(`primo`, che `verify.py` ricava dall'ora degli articoli nel grezzo), poi «Leggi su
9to5Mac →». Gli `extra_links` restano nell'edizione: contano nel numero.

Lo script **non cambia i tag**: dice cosa ha visto, la decisione è tua. Il lint ripete i
suoi avvisi, così non si perdono. Gli articoli già letti restano in
`data/verify/cache.json` per un mese.

