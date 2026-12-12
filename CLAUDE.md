# The Morning Brief — istruzioni operative

Questo progetto produce **una rassegna stampa Apple al giorno** e la pubblica sull'**app
sincronizzata** su GitHub Pages: appunti, salvati e diario seguono l'utente fra Mac e
iPhone. L'indirizzo è in `.app-url`.

La copia Artifact su claude.ai (`.artifact-url`) **non si aggiorna più**: da agosto 2026
Mike legge solo l'app online. `build.py` continua a generare `app/artifact.html`, ma
resta un file locale — non va ripubblicato, e l'indirizzo si tiene solo per storia.

I dati (edizioni, appunti, diario) vivono su Supabase. L'app è un file statico che li legge.

---

## Procedura della corsa giornaliera (ore 6:30)

Esegui **tutti** questi passi, in ordine, da `/Users/mike/Desktop/Tech_news`.

La routine è `trig_01J7324UefKViTdkDcvJeYEk` su claude.ai. Il suo orario è scritto in
**UTC** (`30 4 * * *` = 6:30 con l'ora legale): **il 25 ottobre 2026, quando torna l'ora
solare, va spostato a `30 5 * * *`**, e a fine marzo di nuovo a `30 4`. Alla fine di ogni
corsa `pipeline/costo.py` dice quanto è durata e quanti token ha consumato, e lo registra
in `data/corse.json` (`costo.py --storia` per l'andamento; `costo.py --fasi` scompone la
corsa di oggi passo per passo, con i buchi di tempo fra un comando e il successivo e la
durata di ogni sottoagente — usalo se una corsa va oltre il tetto sotto per capire dove).

**Il tetto è 30 minuti, dalla raccolta alla pubblicazione su Supabase**; dall'11 novembre 2026,
con il revisore, **45 al massimo** (Mike: «ok se sfora i 30 minuti, purché non superi i 45»). Il 2 ottobre 2026
la corsa ne ha presi 98: 23 erano il visualista (risolto, vedi *Il visualista* più sotto,
che ora viene dopo `push.py` e non blocca più la pubblicazione), il resto si è perso fra
letture di articoli una alla volta e una prima stesura fuori misura rifatta dopo il lint.
Quindi: scarica tutti gli articoli da leggere in un solo comando (non uno alla volta), e
scrivi `sintesi`, `descrizione` e l'`approfondimento` già dentro le misure di `lint.py` —
il lint è il collaudo finale, non il primo editor. Se qualcosa non torna, pubblica quello
che c'è (anche senza audio o senza una visualizzazione) invece di far slittare l'uscita:
un'edizione in orario e incompleta su un dettaglio batte un'edizione completa e tardiva.

**Il 7 ottobre 2026** la corsa ha preso 41 minuti e riletto 31,5 milioni di token dalla
cache. La raccolta degli articoli era già in un comando solo, ma tutta la fase di ricerca
— scaricare e leggere ~20 articoli, interrogare `lab.py` e `missed.py`, controllare a mano
i doppioni col grezzo — è girata dentro la sessione principale invece che in un
sottoagente: ogni comando successivo si è portato dietro tutta la conversazione
precedente, e la conversazione cresceva a ogni lettura. Quindi, oltre a quanto sopra:

- **Delega raccolta e lettura a un sottoagente** (strumento Agent, tipo `Explore` o
  `general-purpose`): scarica gli articoli, legge i grezzi, torna con un riassunto delle
  notizie candidate e i dati verificati. La sessione che scrive l'edizione resta piccola
  per tutta la corsa, invece di accumulare decine di estratti d'articolo.
- **Mai stampare un file con immagini o audio incorporati senza filtrare i campi prima**:
  un `grep` o un `cat` su `data/briefs/*.json` rischia di riversare un base64 intero nella
  conversazione, dove resta e si ripaga a ogni passo successivo. Sempre python con
  un elenco esplicito dei campi da mostrare (mai `image`, `audio`).
- **Estrai il testo di tutti gli articoli scaricati con un solo script**, non uno alla
  volta: un ciclo che apre tutti gli HTML scaricati e stampa solo gli estratti utili.
- **Fidati dei verdetti di `threads.py recall` e di `verify.py`**: non ripetere a mano un
  controllo doppioni che lo script ha già fatto (vedi *«STESSO LINK» non sempre vuol dire
  lo stesso indirizzo* più sotto).
- **Non lanciare `audio.py` mentre il visualista non ha ancora salvato**: leggono e
  riscrivono la stessa edizione, e chi finisce dopo sovrascrive chi ha finito prima senza
  i suoi cambiamenti (successo il 7 ottobre: il visualista aveva scritto due `visivi`,
  `audio.py` li ha cancellati riscrivendo il file da una copia precedente). Aspetta la
  notifica di completamento di un passo prima di lanciare il successivo che tocca lo
  stesso file, invece di lanciarli in sequenza stretta.

### 1. Raccolta

```bash
python3 pipeline/fetch.py --hours 26
```

Scrive `data/raw/YYYY-MM-DD.json` con gli articoli delle ultime 26 ore (finestra un po' più
larga di 24h per non perdere i pezzi a cavallo). Segnala i feed irraggiungibili o fermi.

Le fonti attive stanno in `data/sources.json`, non più in `fetch.py`: quelle in panchina
non vengono raccolte (vedi *Manutenzione delle fonti*).

Ogni articolo si porta dietro il **girone** della sua fonte (`tier`), e il girone dice in
che parte dell'edizione finirà:

| Girone | Chi c'è | Dove finisce |
|---|---|---|
| `primaria` | Apple Newsroom, Apple Developer, Apple Developer Releases | fra le notizie, e chiude i rumor; i rilasci portano `novita` |
| `redazionale` | 9to5Mac, MacRumors, Macitynet, iSpazio, BGR, Tom's, The Verge, AppleInsider, iClarified | fra le notizie |
| `larga` | Ars Technica, TechCrunch, Engadget, Gizmodo, TechRadar, Ars Technica Gadget | sonde del radar (l'hardware di consumo: il Kindle è il concorrente dell'iPad mini) |
| `ai` | OpenAI, Google DeepMind, Google AI Blog, Apple Machine Learning, NVIDIA, The Decoder, TechCrunch AI, Ars Technica AI, MIT Technology Review AI, The Verge AI, Wired AI, ZDNet AI, MIT News AI, Interconnects, Import AI | sezione *AI*, strato cronaca |
| `lab` | Simon Willison, One Useful Thing, Latent Space, Anthropic cookbook, Matt Wolfe, AI Explained | sezione *AI*, strato LAB |
| `banco` | DDay.it, HDblog, GSMArena, Android Authority, Andrea Galeazzi, MKBHD | sezione *Sul banco* |
| `games` | venti testate di giochi, PlayStation in testa, più due ricerche Google News per GTA VI | scheda *Games* (la compone `rubriche.py`; GTA VI l'agente `gta`) |
| `spazio` | venticinque fonti di scienza, da Nature e Science a Il Post, più tre Google News | scheda *Scienza* (`rubriche.py`; la chiave resta `spazio`) |

Le fonti di AI, Games e Scienza, con il perché di ognuna e quelle scartate, stanno in
`docs/schede/fonti-2026-11-05.md`. **La scheda Tech non c'è più** (5 novembre 2026, Mike:
«niente tech»): il girone `tech` è vuoto, le sue testate generaliste sono passate a `larga` e
le altre in panchina.

Il girone `ai` comprende anche **The Robot Report** e **IEEE Spectrum Robotica**: i robot stanno
nella scheda AI (lab `robot`), non in una scheda a parte.

`ai`, `lab` e `banco` pubblicano a strappi: un laboratorio annuncia quando ha finito, un canale
quando il video è montato. Il campanello dei feed muti per loro suona dopo una settimana
(dodici giorni per i video), non dopo un giorno, e `feedcheck.py` non li manda in panchina
per una settimana di silenzio.

```bash
python3 pipeline/social.py --hours 30
```

Raccoglie le discussioni — Reddit, Hacker News e quello che hai incollato a mano in
`data/social/manual.md` — e le divide in due mucchi: **eco** (si parla di una notizia che
abbiamo già) e **nuovo** (se ne parla e da noi non c'è). Il secondo mucchio è il motivo
per cui esiste il passo: a volte lì dentro c'è una cosa che le testate non hanno ancora.

```bash
python3 pipeline/lab.py --hours 30
```

Raccoglie **cosa ci fa la gente** con i modelli: il top del giorno di r/ClaudeAI, r/OpenAI,
r/ChatGPT, r/LocalLLaMA; le Show HN con trazione; le fonti LAB già scaricate da
`fetch.py`; le liste curate «awesome» su GitHub; e i link che hai incollato in
`data/social/manual.md`. Ogni link a X viene aperto con fxtwitter: testo, autore, mi piace,
visualizzazioni, miniatura. È la materia dello strato *LAB* della sezione AI (vedi *La
sezione AI* e *La caccia LAB*).

#### Le schede GAMES e SCIENZA, e la sezione GTA VI

Le scrivono gli agenti **`schede`** (Games e Scienza) e **`gta`** (la sezione GTA VI), su Opus, in
background e mai sul percorso critico. **Le regole complete — fonti, pesi, traduzione, le regole di
Mike, GTA VI, le chicche — stanno in `docs/corsa/schede-games-scienza.md`**: gli agenti le leggono
da lì, la regia non ne ha bisogno. Per la regia contano tre cose:

```bash
nohup sh -c "python3 pipeline/rubriche.py; python3 pipeline/schede.py > /tmp/schede.log 2>&1; python3 pipeline/gta.py > /tmp/gta.log 2>&1" > /tmp/rubriche.log 2>&1 &
```

(lo lancia già `mattino.py`); `rubriche.py --merge` ricopia nell'edizione le schede e la sezione
GTA VI (lo fanno `chiudi.py prepara` e `fine`); **niente spoiler su GTA VI** — `spoiler.py` le toglie
e il lint dà errore.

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

**Le decisioni di Mike** (dal 15 novembre 2026). Quello che Mike fissa parlando con gli agenti nella
redazione di TMB arriva alla corsa da solo: una routine a parte copia ogni mattina il registro in
`data/redazione/decisioni.json`, e `pipeline/decisioni.py` dà a ciascuno le sue. `mattino.py` le
stampa in fondo alla raccolta: quelle «per la regia» e «per tutta la redazione» sono tue; quelle
«per il lettore» mettile in fondo al compito del sottoagente di lettura. Redattore, revisore,
visualista, `ai`, `schede` e `gta` leggono le proprie da sé (`decisioni.py --per <id>`, sta nel loro
file). Sono indicazioni di Mike e si rispettano, **dentro** le regole di questo file: non cambiano
mai un fatto, e contro una regola scritta (le misure del lint, «non inventare nulla») vince la
regola. Se non stampa niente, non ce ne sono.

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

#### Chi scrive la prosa — il redattore su Opus

**Dal 3 novembre 2026 le notizie le scrive un sottoagente su Opus**, `.claude/agents/redattore.md`
(Mike, 2 novembre: «usiamo Opus per la scrittura»; la rilettura dei token si affronta dopo). In un
confronto alla pari su una stessa notizia Opus era più prudente nel separare fatto e ipotesi,
Sonnet più incisivo nel titolo: la differenza è piccola, e se Opus non ripaga si torna a Sonnet
cancellando una riga dal prompt della routine. La regia resta alla sessione principale (Sonnet):

1. la **lettura** va a un sottoagente, che scrive `/tmp/lettura-<giorno>.md` (non è nel repo);
2. la regia scrive nell'edizione `date`, `title`, `window`, `stats`, `feed_notes`; dal 13 dicembre
   2026 `radar`, `social`, `banco` e `recap` li scrive il sottoagente **`cronista`** (Sonnet,
   `.claude/agents/cronista.md`) in `data/cronista/<giorno>-sezioni.json`, e la regia li porta
   nell'edizione con `pipeline/cronista.py fondi` prima del redattore (se non consegna, li scrive lei);
3. il **redattore** aggiunge `news`, `top3`, `intro`, gli approfondimenti, `citazione`,
   `editoriale`, `prossimo`, senza cancellare niente di quello che c'è;
4. se non consegna, la regia scrive le notizie da sé: un'edizione in Sonnet batte nessuna.
5. **dall'11 novembre 2026, la seconda mano**: appena il redattore consegna, la regia chiama il
   sottoagente **`revisore`** (`.claude/agents/revisore.md`, Opus) con una chiamata normale, non in
   background, passandogli la data, l'edizione e la lettura. Rilegge notizie, approfondimenti,
   `intro` e «Il punto» e li corregge secondo `docs/stile/linee-editoriali.md`, cambiando le parole
   e mai i fatti (`pipeline/revisione.py` lo controlla). Tetto 10 minuti; se non consegna,
   l'edizione esce con la prosa del redattore. **Questo passo va fatto anche se il prompt della
   routine non lo nomina**: il prompt su claude.ai si aggiorna a mano, e `routine/prompt.md` è la
   versione giusta da incollarci.

Il resto della procedura (verify, immagini, lint, push, visualista) non cambia. Le regole di
scrittura che seguono valgono per il redattore; stanno anche, in forma breve, nel suo file.

#### La corsa in tre script — risparmio token, fase 1 (dal 6 novembre 2026)

Ogni passo della regia rilegge tutta la conversazione: il 3 novembre 2026 la corsa ha riletto
41 M di token, quattro quinti nella regia, quasi tutti in passi meccanici (comandi uno alla
volta, attese a vuoto, lint ripetuti, commit forzati dall'hook di Stop del cloud). Da qui tre
script che fanno **gli stessi comandi di prima, nello stesso ordine**, e stampano solo l'utile:
`mattino.py` (raccolta, uscite intere in `/tmp/corsa/*.txt`), `chiudi.py prepara | pubblica |
fine` (la coda; `verify.py` resta fuori perché dopo decide il modello) e `salva.py` (commit in
tre punti fissi). In più `aspetta.py` blocca finché la lettura non scrive `<!-- fine lettura -->`,
`campi.py` stampa solo i campi chiesti di un JSON, e `qualita.py` controlla le soglie dure
dell'edizione (base: 3 novembre 2026). `costo.py` divide il conto per registro e per modello,
e `costo.py --confronto 2026-11-06` mostra il prima e il dopo. Il prompt della routine sta in
`routine/prompt.md` (quello di prima in `routine/prompt-pre-risparmio.md`, e il codice nel tag
`corsa-pre-risparmio`). Piano, pareri e stime: `docs/risparmio-token/`. La fase 2, il
«cronista» per radar, social, banco e recap, è accesa dal 13 dicembre 2026 dopo una prova a vuoto
(il prompt di prima: `routine/prompt-pre-cronista.md`).

Lo stesso giorno, due correzioni alle fonti: il feed ufficiale dei rilasci Apple («Apple
Developer Releases», girone primaria: ogni iOS/macOS, beta o finale, entra nel grezzo) e la
pagina 2–3 dei feed troncati per profondità (iSpazio ne dava 10, cioè poche ore nelle serate
piene). `fetch.py` segnala «feed troncato» per quelli che non si possono sfogliare: MacRumors
e The Verge, per ora.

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

`feed_notes`: segnala i feed muti o fermi rilevati al passo 1. **Non compare più
nell'app** — è diagnostica della pipeline, non roba da leggere a colazione: resta
nell'edizione e si guarda dal Mac con `lint.py` e `feedcheck.py`.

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

#### La sezione AI — `ai`

La scrive l'agente **`ai`** (Opus, `.claude/agents/ai.md`) dal dossier di `pipeline/ai_dossier.py`,
in background; scrive solo `data/ai/<giorno>-sezione.json`, che `rubriche.merge` porta
nell'edizione. **Le regole complete — cronaca e LAB, i campi, il fronte, la caccia LAB — stanno in
`docs/corsa/sezione-ai.md`.** La regia le legge da lì solo nel ripiego, se l'agente non consegna.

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

#### L'approfondimento — `approfondimento`

Le prime cinque notizie hanno un approfondimento: un articolo, non un modulo. **Le regole complete —
i campi, le misure, le voci, le letture, il kit delle visualizzazioni, il visualista — stanno in
`docs/corsa/prosa.md`**, insieme a *La vista Magazine* (`citazione`, `editoriale`) e a *La plancia
del mattino* (`prossimo`, `borsa`). Le leggono il redattore e il visualista; la regia solo se deve
scrivere la prosa da sé (il ripiego).

**Il visualista viene dopo la pubblicazione, mai prima**: edizione, immagini, lint, `push.py` con i
`visivi` vuoti → visualista (chiamata normale, massimo 8 minuti) → lint → `push.py`.

#### La vista Magazine — `citazione` e `editoriale`

→ `docs/corsa/prosa.md`.

#### La plancia del mattino — `prossimo` e `borsa`

→ `docs/corsa/prosa.md`. `borsa` lo scrive `python3 pipeline/borsa.py` (lo lancia `chiudi.py
prepara`); se Yahoo non risponde il riquadro manca, la corsa no.

#### Controllo prima di pubblicare

```bash
python3 pipeline/threads.py sync && python3 pipeline/facts.py sync
python3 pipeline/lint.py
```

I due `sync` registrano fili e metriche nuove e ne ricopiano le etichette dentro le
edizioni — **vanno lanciati sempre**, altrimenti l'app mostra lo slug al posto del nome.

Prima del collaudo, la verifica delle fonti: `python3 pipeline/verify.py` (vedi *La verifica*).

`lint.py` collauda l'edizione contro le regole di questo file: campi obbligatori, rank
senza buchi, descrizioni senza un solo dato concreto, citazioni senza attribuzione,
doppioni, tono da creator, rumor senza previsione. **Anche fra un giorno e l'altro**: una
voce (notizie, AI, radar, banco, discussioni) con un link già uscito in una vecchia
edizione è un errore; un titolo molto simile a una voce dei tre giorni prima è un avviso,
a meno che le due non abbiano lo stesso `thread` — allora è un seguito dichiarato. Distingue **errori** (l'edizione è
rotta, si sistema prima di pubblicare) da **avvisi** (fuori misura, spesso voluto, ma
da guardare), ed esce con 1 se trova errori. Con `--links` controlla anche che ogni
indirizzo apra davvero.

Per i controlli più fini, che il lint non ripete:

```bash
python3 pipeline/threads.py check && python3 pipeline/claims.py check && python3 pipeline/facts.py check
```

#### Il gusto — come legge Mike, `taste.py`

La rassegna impara da come Mike legge (segnali dell'app), non dai pollici. `python3 pipeline/taste.py`
stampa i declassamenti attivi e le caselle del radar; `taste.py report` il briefing ogni 14 giorni.
Tre regole non negoziabili: **si declassa, non si cancella**; **il nucleo Apple non si tocca**;
**quello che non si è visto non conta**. Pesi, assi, stati dei topic del radar: `docs/corsa/gusto.md`.

### 3. Immagini

```bash
python3 pipeline/images.py
```

Legge l'og:image di ogni articolo fra i primi otto e di ogni voce AI, e la incorpora
nell'edizione come data URI. Quattro formati: 16:9 da 480px per le notizie dalla sesta in
giù e per il LAB, **800px per le prime cinque e 1280 per la notizia di apertura** (nelle
schede della Magazine a 480 si vedevano sgranate), e **quadrata da 240px per la cronaca AI**
(la miniatura di fianco al titolo). Incorporare invece di linkare serve perché le immagini
funzionino offline e perché la copia su Artifact le mostri — la sua CSP blocca ogni
richiesta esterna.

**Niente loghi sulle foto, niente foto sgranate** (2 novembre 2026, Mike: il «9TO5MAC» in un
angolo, la fascia di GSMArena col nome gigante). Per le prime cinque `images.py` prova la
notizia e poi le altre testate in `extra_links`, e tiene la prima foto senza marchio e larga
abbastanza (1100px d'origine per l'apertura, 700 per le altre); se c'è solo quella col
marchio, taglia la striscia in basso dove sta il logo (`WATERMARK`: i siti che firmano le
foto, con quanto tagliare). Stampa da dove ha preso la foto, se ha tagliato e se è rimasta
sgranata, e il lint lo ripete: una foto stretta fra le prime cinque si sostituisce prima di
pubblicare, con quella di un'altra testata della stessa notizia. Un sito nuovo che firma le
foto si aggiunge a `WATERMARK`.

480px perché sul telefono la foto occupa tutta la colonna (~341 punti): a 300px si vedeva
la sgranatura. Se un giorno cambi di nuovo il formato, `--refresh` riscarica anche le
immagini già presenti e `--all` lavora su tutto l'archivio; una fonte che non risponde
lascia al suo posto l'immagine vecchia invece di cancellarla.

```bash
python3 pipeline/images.py --all --refresh && python3 pipeline/push.py --all
```

Costo: circa 550 KB per edizione (400 prima delle foto grandi) — otto notizie, la foto grande di apertura, le schede LAB
e le miniature della cronaca AI. Fa un centinaio di MB l'anno, quindi `--prune` non è un
vezzo: toglie le immagini (notizie e AI) alle edizioni oltre i giorni indicati. Ogni tanto
alleggerisci l'archivio, poi ricaricalo:

```bash
python3 pipeline/images.py --prune 60 && python3 pipeline/push.py --all
```

### 3b. La voce degli approfondimenti — sospesa

**Dal 1 novembre 2026 la corsa non lancia `audio.py`.** Come funziona, per il giorno in cui si
riaccende: `docs/corsa/audio.md`.

### 4. Pubblicazione sull'app sincronizzata

```bash
python3 pipeline/push.py
```

Carica l'edizione di oggi nella tabella `brief_editions` di Supabase. L'app la vede al successivo
avvio o cambio di scheda: **il file dell'app non va ritoccato**.

Subito dopo, l'alleggerimento automatico: ogni 15 giorni toglie le immagini alle edizioni
più vecchie di 15 giorni e gli audio a quelle oltre i 30, e le ricarica su Supabase (altrimenti l'app scarica troppi MB e
può andare in timeout senza avvisare). Ricorda l'ultima volta in `data/prune.json`, quindi
va lanciato **ogni giorno**: salta da solo se non è ancora ora.

```bash
python3 pipeline/prune_auto.py
```

### 5. Il commit della continuità

L'edizione è su Supabase, ma i file che tengono la memoria fra una corsa e l'altra — fili
aperti, previsioni, stato del radar, pollici — vivono in `data/`. Senza commit, la corsa di
domani riparte da zero.

```bash
git checkout -b claude/rassegna-$(date +%F)
git add data/ && git commit && git push -u origin claude/rassegna-$(date +%F)
```

**Il prefisso `claude/` non è un vezzo: è l'unica cosa che fa scattare il merge.** Il
workflow `.github/workflows/merge-claude-branches.yml` ascolta solo `claude/**` e unisce da
sé su `main`. Un branch chiamato `rassegna-2026-09-08` viene spinto, sembra andato a buon
fine, e resta lì per sempre: è successo l'8 e il 9 settembre 2026, e quelle due edizioni
sono rimaste fuori da `main` finché non le si è unite a mano. Niente pull request: ci pensa
il workflow.

### 6. Chiusura

Un messaggio breve: data dell'edizione, le tre notizie di apertura, quante notizie selezionate
su quanti articoli letti, eventuali feed muti. Se una previsione è stata chiusa, una riga anche
su quella. Nient'altro.

---

## Manutenzione delle fonti (una volta a settimana, il lunedì)

La fa la routine del lunedì (`routine/fonti-settimanale.md`). **Le regole — `feedcheck.py`, la
panchina, `--retest`, `--discover`, mai panchina sotto le due settimane di dati — stanno in
`docs/fonti/manutenzione.md`: chi lavora sulle fonti le legge da lì prima di cominciare.** Le fonti
monitorate, con il perché: `docs/fonti/fonti-monitorate.md`; quella che comanda è `data/sources.json`.

## Quando cambia l'app (non ogni giorno)

**Prima di toccare `pipeline/template.html`, `build.py` o `publish_site.py` leggi `docs/app.md`**:
come si pubblica l'app, lo stile (la sigla di *The Morning Show*), la Magazine, il Duo, le chicche,
la sincronizzazione, l'account dei colleghi. La corsa quotidiana non ne ha bisogno: le edizioni
viaggiano sul database.

**Solo `mike3am-dev`, nessun altro account.** Prima di scrivere qualsiasi cosa su GitHub, una corsa
in cloud verifica con chi è autenticata (`salva.py` lo fa da sé). Se il login non è `mike3am-dev`,
**non si spinge niente da nessuna parte** e non si cerca un'altra strada: si dice a Mike quale
identità ha risposto; l'edizione resta comunque pubblicata su Supabase.

## La redazione di TMB (non fa parte della corsa)

La redazione virtuale in 3D (Olivia, Tobia, Ettore, Ivo, Lea…): un'interfaccia sul lavoro della
corsa, che **la corsa non lancia, non legge e non aspetta**. Tutto in `docs/redazione/` (si parte da
`regole.md` e `progetto.md`) e in `redazione/`. **Le sue due routine sono in pausa** (registro e
modellino dall'11 dicembre, il cantiere dal 12 dicembre 2026: Mike vuole una corsa al giorno e il
controllo del lunedì, nient'altro). Finché restano spente, le decisioni prese parlando con gli
agenti non arrivano da sole alla corsa: `data/redazione/decisioni.json` resta quello dell'ultima
copia. **All'inizio di una sessione di lavoro sulla redazione o sulla corsa, leggi il registro e di'
a Mike se ci sono incarichi aperti** (dettagli in `docs/redazione/regole.md`).

## Struttura

La mappa dei file — ogni script della pipeline, ogni cartella di `data/`, la redazione, Supabase —
sta in `docs/struttura.md`. `app/` è output generato: non si modifica a mano. `.env.local` tiene i
segreti e resta sul Mac.
