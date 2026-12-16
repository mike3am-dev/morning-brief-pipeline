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

**Le regole per scegliere e scrivere le notizie — memoria (`threads`, `claims`, `facts`, `missed`,
`recall`), `eco.py` e i più racconti per notizia, lo schema dell'edizione e le regole editoriali,
`origine`, `reparto`, `tag`, `reliability`, pastiglie, fili, previsioni, rilasci con `novita`,
numeri, pagelle, `verify.py` — stanno in `docs/corsa/notizie.md`.** Le leggono il lettore, il
redattore e il revisore; la regia solo se scrive le notizie da sé (il ripiego). In breve, per tutti:
Apple al centro, 15–20 notizie, **non inventare nulla**, accenti veri, linee editoriali in
`docs/stile/linee-editoriali.md`, ogni `RUMOR` con un `claim`, mai una notizia da un articolo solo
quando ce ne sono altri. `verify.py` non cambia i tag: dice cosa ha visto, la decisione è della regia.

**Le decisioni di Mike** (dal 15 novembre 2026). Quello che Mike fissa parlando con gli agenti nella
redazione di TMB arriva alla corsa da solo: una routine a parte copia ogni mattina il registro in
`data/redazione/decisioni.json`, e `pipeline/decisioni.py` dà a ciascuno le sue. `mattino.py` le
stampa in fondo alla raccolta: quelle «per la regia» e «per tutta la redazione» sono tue; quelle
«per il lettore» mettile in fondo al compito del sottoagente di lettura. Redattore, revisore,
visualista, `ai`, `schede` e `gta` leggono le proprie da sé (`decisioni.py --per <id>`, sta nel loro
file). Sono indicazioni di Mike e si rispettano, **dentro** le regole di questo file: non cambiano
mai un fatto, e contro una regola scritta (le misure del lint, «non inventare nulla») vince la
regola. Se non stampa niente, non ce ne sono.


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

`feed_notes`: segnala i feed muti o fermi rilevati al passo 1. **Non compare più
nell'app** — è diagnostica della pipeline, non roba da leggere a colazione: resta
nell'edizione e si guarda dal Mac con `lint.py` e `feedcheck.py`.

#### Radar, discussioni, «Di cosa si parla», ripescaggio

Li scrive il **cronista**; **le regole complete stanno in `docs/corsa/sezioni-brevi.md`**. In breve:
radar 0–5 voci e mai riempire, niente che spetti alle schede AI, Games o Scienza; social 3–5;
banco 3–5 con `perche` scritto come la risposta pronta per il cliente; recap 0–2 con `signal`;
titoli sempre in italiano.

#### La sezione AI — `ai`

La scrive l'agente **`ai`** (Opus, `.claude/agents/ai.md`) dal dossier di `pipeline/ai_dossier.py`,
in background; scrive solo `data/ai/<giorno>-sezione.json`, che `rubriche.merge` porta
nell'edizione. **Le regole complete — cronaca e LAB, i campi, il fronte, la caccia LAB — stanno in
`docs/corsa/sezione-ai.md`.** La regia le legge da lì solo nel ripiego, se l'agente non consegna.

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

Incorpora nell'edizione le foto delle prime otto notizie e delle voci AI (lo lancia `chiudi.py
prepara`). Niente loghi, niente foto sgranate: una foto stretta fra le prime cinque si sostituisce
con quella di un'altra testata della stessa notizia. Formati, `WATERMARK`, `--refresh`, `--all`,
`--prune`: `docs/corsa/immagini.md`.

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
