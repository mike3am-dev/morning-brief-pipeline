<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

#### La sezione AI — `ai`

**Dal 5 novembre 2026 la scrive un agente su Opus**, `.claude/agents/ai.md` (Mike: «basta che
la prosa sia stesa da Opus»), non più la regia. `pipeline/ai_dossier.py` (lanciato da
`mattino.py` appena finito `lab.py`) prepara `/tmp/corsa/ai-dossier.txt`: la cronaca del girone
`ai` con gli articoli aperti, il LAB del grezzo e di `lab.py`, gli appunti di Mike, le voci dei 14
giorni prima con il loro filo, il fronte fino a ieri. L'agente gira in background in parallelo
alla lettura, fa anche la caccia LAB sul web, e scrive **solo** `data/ai/<giorno>-sezione.json`;
`rubriche.merge` lo porta nell'edizione (in `chiudi.py prepara`, o in `fine` se arriva dopo). Se
non consegna, `prepara` lo dice e la regia scrive la sezione da sé: è il ripiego. Le regole che
seguono valgono per l'agente.

Non è «notizie AI»: è **cronaca e LAB insieme**. Cosa fanno i laboratori, e cosa ci fa
la gente. **6–12 voci** al giorno, una decina come misura giusta, e almeno un terzo deve
essere LAB — solo cronaca è metà sezione, e il lint lo dice.

Nell'app le voci AI stanno **solo nella scheda AI**, non nell'edizione: sarebbero un doppione.
E la scheda mostra **una sola edizione per volta, come le notizie Apple nella home**: segue
il giorno che stai leggendo, e i giorni prima si raggiungono dall'archivio. Fino all'11
settembre 2026 impilava tutto l'archivio di seguito, così sotto le voci di oggi
ricomparivano quelle di ieri: una scheda che si allungava da sola invece di svuotarsi ogni
mattina.

La scheda ha **due blocchi con due forme**. «Cosa è successo» (la cronaca) è un
dispaccio: righe fitte, laboratorio e titolo, con una **miniatura quadrata a destra** come
in un lettore di feed. Quella foto non racconta il fatto — spesso è l'illustrazione del
pezzo — e non deve pretendere di farlo: serve a dare un appiglio all'occhio in una colonna
di soli titoli. Se manca, la riga sta in piedi lo stesso. «Cosa puoi provare» (il LAB) è
una galleria: **la foto è il risultato** — la città in 3D, la casa ricostruita da una foto,
il render del pellicano — e sotto c'è la riga «prova». È la foto che fa dire «ah, si può
fare questo?», che è esattamente quello che funziona su X.

Quindi **ogni voce LAB ha bisogno di un'immagine che mostri il risultato**: `images.py` la
ricava dal link (og:image, miniatura YouTube, anteprima ufficiale del post Reddit, media del post su X via
fxtwitter). Un link il cui og:image è un'illustrazione generica o un logo è un
motivo per preferirne un altro sullo stesso fatto — il post su X con il video, la pagina
del progetto, il thread Reddit con l'immagine. Il lint avvisa quando una voce LAB resta
senza foto. Sulla cronaca `images.py` prende la stessa og:image ma la ritaglia **quadrata a
240px** (~6 KB): lì il criterio è più largo, perché quella miniatura non deve dimostrare
niente, e una voce senza foto non è un problema — il blog di Simon Willison non ne ha, e va
benissimo così.

```json
{"id": "gpt-6-astra", "lab": "openai", "kind": "modello",
 "title": "…", "sintesi": "Una frase intera, con un dato: è la riga che si legge a voce chiusa",
 "note": "3 righe: cos'è, che numeri porta",
 "apple": "Una riga: cosa c'entra con Apple, o «niente, per ora»",
 "link": "…", "source": "OpenAI"}

{"id": "claude-contabilita", "lab": "anthropic", "kind": "uso",
 "title": "…", "note": "3 righe: cosa ha fatto, come, cosa ne è uscito",
 "prova": "Come lo provi tu, in una riga: il prompt, la funzione, il primo passo",
 "link": "…", "source": "Reddit r/ClaudeAI"}
```

`lab` ∈ `anthropic` · `openai` · `google` · `meta` · `apple` · `aperti` · `robot` · `altri`
(`robot`: umanoidi, braccia, Boston Dynamics — i robot vivono nella scheda AI; `aperti`: i
laboratori dei pesi aperti, Mistral, Kimi, Qwen, DeepSeek, che prima finivano in `altri`).
`kind` decide lo strato: **cronaca** = `modello` · `funzione` · `affari` · `regole` ·
`ricerca`; `modello` è **solo per i modelli di punta**, quelli che cambiano il fronte — un
modello per la musica, il meteo o la voce è `funzione` o `ricerca`; **LAB** = `uso` (qualcuno risolve una cosa vera) · `demo` (una cosa
costruita che puoi provare) · `trucco` (un prompt, una funzione, un modo d'uso) ·
`sapevi` («sai che puoi…»: c'è già e nessuno la usa).

**`sintesi` è la riga che si legge a voce chiusa** sulle notizie: una frase intera che
sta in piedi da sola, con il dato che conta — mai un troncamento con i puntini, che il
lint segnala. **`prova` è la sezione** sul LAB: ogni voce LAB deve dire come lo provi tu,
in una riga — nella galleria è la riga gialla sotto il titolo, sempre visibile.

**Nella Magazine la scheda AI è un feed solo, con la grammatica di Apple** (5 novembre 2026;
le due schede Notizie/LAB restano nella Classica; la prima versione, con l'apertura sul rosso
pieno e il dispaccio nel condensato, Mike l'ha bocciata: «non leggo, e sotto è morto»): niente
testatina; **«In apertura»** con la prima voce di cronaca in una scheda grande su carta (il
laboratorio come testata, il genere, il titolo, la riga intera), due affiancate; **il fronte come
tabellone** (vedi sotto); **«E Apple?»**, una volta sola, con le voci la cui riga `apple` dice
qualcosa; **«Cosa puoi provare»**, il LAB con la foto del risultato e il **foglietto giallo
«Prova»**; **«In breve»**, il resto della cronaca in schede brevi a due colonne.
Il codice è `renderAIMag` in `pipeline/template.html`. Niente filtri per laboratorio: i segnali
decidono chi pesa di più. Senza `prova` una voce LAB è una curiosità; il lint la respinge.

**La riga `apple` si scrive solo quando c'entra davvero** (5 novembre 2026): 69 voci su 138
dicevano «niente, per ora», e ripetuta su ogni riga non diceva niente. Ora sta una volta sola in
cima, nel riquadro «E Apple?», e la voce che non tocca Apple la lascia vuota (il lint avvisa
su un «niente…»).

**Il foglietto «Prova»** sulle voci LAB: oltre a `prova` (la riga, sempre), quando l'autore
li ha pubblicati, `prompt` (il prompt vero, letterale, nella lingua originale, con
`prompt_lingua`: nell'app è in monospazio col tasto **Copia**), `strumento` («Codex + Blender
MCP»), `costo` («4 $ di API»), `segnale` («1,2 milioni di visualizzazioni su X»). **Mai un
prompt ricostruito**: se l'autore non l'ha scritto, il campo non c'è.

**Il fronte.** L'app mostra nella scheda AI **un tabellone nero**, una colonna per laboratorio
(Anthropic · OpenAI · Google · Meta · Apple · Aperti · Altri · Robot): il **nome breve** del
modello in condensato pesante, i pallini delle settimane in carica, e la colonna di chi ha
rilasciato oggi in rosso. Lo ricava da solo dalle voci
`kind: "modello"` dell'archivio: per ogni laboratorio **il più recente di punta**, non il più
recente e basta (prima Anthropic mostrava Haiku); se l'ultimo che conosce non è di punta, la
colonna lo dice («veloce»). Quindi ogni modello nuovo va scritto come voce `modello` con:

```json
"modello": {"nome": "GPT-6.1 Terra", "famiglia": "punta"}
```

`nome` è il nome breve, entro 22 caratteri (mai una frase); `famiglia` ∈ `punta` · `veloce` ·
`aperto`. Il lint avvisa se manca il nome. Per le voci vecchie senza il campo, l'app ricava il
nome dal titolo. Niente registro a parte.

Da dove viene: la cronaca dal girone `ai` del grezzo; il LAB da `lab.py`
(Reddit, Show HN, le fonti `lab`, i tuoi appunti da X in `manual.md`). Quello che cattura
Mike su X è esattamente questo: «GPT-6 Astra mi ha ricreato Sydney in 3D», «una casa in
3D da una foto», «un sito di anatomia in 2.234 pezzi» — cose fatte, con un'immagine.
Ogni post così incollato in `manual.md` è una voce `demo` o `uso` già pronta. Un thread su X
che ti ha colpito è già una voce `uso`: incolla il link con tre parole, il resto lo fa la
corsa del mattino.

**La caccia LAB — come si trovano queste cose.** Il 6 settembre 2026 Mike ha portato
cinque post da X che sono il modello esatto della sezione: la Notte stellata di Van Gogh
resa mondo 3D percorribile, un paesaggio urbano modellato in Blender da una sola foto, un
gioco di pigmenti per indovinare la tinta, un atlante 3D dell'anatomia dentale, Pong neon
su Apple TV da un prompt di tre righe. Hanno tutti la stessa forma, ed è quella da cercare:

- **prima persona e verbo fatto**: «ho usato Astra per…», «I built…», «gli ho passato una
  foto e…». Non «Astra può», non un articolo che ne parla: la persona che l'ha fatto.
- **un risultato che si vede**: video o immagine del prodotto finito, non del prompt.
- **il come**: il prompt, il setup (Codex + Blender MCP), quanto è costato — è la riga
  `prova` già scritta.
- **il segnale**: mi piace e visualizzazioni. Un post da 300.000 visualizzazioni è già
  passato al vaglio di molta gente.

Dove si cerca, in ordine di resa:

1. **Le liste curate** su GitHub (`AWESOME` in `lab.py`): a ogni lancio grosso qualcuno
   apre un repository «awesome-<modello>» con i post originali e i nomi degli autori.
   `lab.py` le legge, apre ogni post con fxtwitter e li ordina per visualizzazioni. È il
   modo onesto di arrivare a X senza raschiare X: la selezione l'ha già fatta qualcuno.
   Le liste però sono **ferme**: ogni mattina la stessa pagina, con gli stessi post più
   visti in cima. Fra il 10 e il 30 settembre 2026 trentanove voci LAB sono uscite due o
   tre volte, cinque solo il 30. Da allora `lab.py` salta tutto quello che è già uscito
   in edizione *prima* di riempire la quota, e lo elenca in fondo come «escluse».
2. **Reddit e Show HN**, che `lab.py` già raccoglie: lì i post di X vengono ripostati.
3. **La ricerca web**, che la routine ha: `"GPT-6 Astra" "I used"`, `"I built" site:x.com
   Astra`, il nome del modello più *Blender*, *3D*, *game*, *app*. I risultati su x.com si
   leggono con `common.xpost`, che dà testo, autore, numeri e miniatura.
4. **`data/social/manual.md`**: quello che Mike ha visto lui. Ha la precedenza su tutto:
   se c'è un link lì, entra, con la foto del post.

Un post su X **si cita con il suo indirizzo `x.com/<autore>/status/<id>`**, mai con il
profilo: senza l'id non c'è foto e non c'è verifica. Se l'indirizzo non si trova, la voce
non si scrive.
