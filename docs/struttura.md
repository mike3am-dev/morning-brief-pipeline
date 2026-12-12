<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

## Struttura

```
pipeline/fetch.py        raccolta RSS, filtro temporale, dedup per URL
pipeline/sources.py      il registro delle fonti: attive, in panchina, riprove
pipeline/social.py       Reddit + Hacker News + appunti a mano  ->  data/social/
pipeline/common.py       lettura/scrittura archivio, somiglianza fra titoli, tabelle
pipeline/threads.py      i fili delle storie: registro, sync, proposte, cronologia
pipeline/claims.py       le previsioni: aperte, verdetti, pagelle per fonte
pipeline/facts.py        i numeri seguiti nel tempo: serie, derive, registro
pipeline/taste.py        i pollici  ->  declassamenti + caselle del radar + briefing
pipeline/missed.py       ripescaggio: le non date (copertura + trazione) e le perse da te (segnali)
pipeline/rubriche.py     le schede GAMES e SCIENZA: raccolta, punteggio, Gemini  ->  data/rubriche/
pipeline/ai_dossier.py   il dossier della scheda AI per l'agente `ai` (cronaca con gli articoli, LAB, storico, fronte)
pipeline/schede.py       il dossier delle schede Games e Scienza per l'agente `schede` (gli articoli aperti)
pipeline/attese.py       il registro dei giochi attesi (barre «In caricamento»)  ->  data/games/attese.json
pipeline/gta.py          il dossier di GTA VI per l'agente `gta` (Reddit, X, YouTube)  ->  data/gta/
pipeline/lab.py          Reddit AI + Show HN + fonti LAB + appunti  ->  data/lab/
                         (salta tutto quello che è già uscito in edizione)
pipeline/verify.py       la catena delle fonti: origini, riprese, parola di Apple
pipeline/eco.py          quanto gira una notizia fuori dalle nostre testate (Google/Bing News),
                         chi l'ha data per prima, e gli altri articoli da leggere (--leggi)
pipeline/audio.py        gli approfondimenti letti ad alta voce (Piper) -> Supabase Storage
pipeline/lint.py         il collaudo dell'edizione contro le regole di questo file
pipeline/revisione.py    la guardia del revisore: fotografa la prosa, ripristina i campi protetti, segnala
                         numeri nuovi e formule vietate
docs/stile/              le linee editoriali di Mike, con gli esempi del prima e del dopo
pipeline/decisioni.py    le decisioni di Mike dal registro della redazione, per la regia e per ogni agente
pipeline/accenti.py      gli accenti scritti con l'apostrofo (meta', gia'): li trova, --fix li corregge
pipeline/borsa.py        la chiusura di AAPL per la plancia della Magazine (Yahoo Finance)  ->  `borsa`
pipeline/feedcheck.py    salute delle fonti + ricerca di candidate nuove
pipeline/images.py       og:image  ->  data URI incorporati nell'edizione
pipeline/icon.py         disegnava app/icon.png (monogramma + pallini); dall'8 nov 2026 l'icona è
                         l'alba di Mike, in app/icone/ (chiara, scura, e il monogramma di prima)
pipeline/publish_site.py app  ->  site/index.html  ->  GitHub Pages (API Contents, GITHUB_TOKEN)
pipeline/build.py        archivio  →  app/index.html (cloud). Genera anche app/artifact.html,
                         che però non si pubblica più: resta un file locale.
pipeline/push.py         edizioni  →  tabella brief_editions su Supabase
pipeline/upload_app.py   app/index.html  →  Supabase Storage
pipeline/template.html   la web app: stile, markup, accesso, sincronizzazione.
                         I segnaposto /*__MODE__*/ /*__CONFIG__*/ /*__BRIEFS__*/ /*__APP_URL__*/
                         vengono sostituiti da build.py.
supabase/functions/app/  la Edge Function che serve la pagina come HTML
supabase/config.toml     configurazione CLI per la distribuzione della funzione
supabase/migrazioni.sql  i ritocchi allo schema, da lanciare a mano nell'editor SQL.
                         Idempotenti: rilanciarle non fa danno.
supabase/schema.sql      tabelle e regole di sicurezza (già eseguito una volta).
                         Tre tabelle prefissate: brief_editions, brief_marks, brief_diary.
                         Convivono in un progetto Supabase usato anche da altre app.
supabase/config.json     url + anon key. Pubblici, ma non versionarli per abitudine.
.env.local               SUPABASE_SERVICE_KEY + GITHUB_TOKEN. Segreti, restano solo sul Mac.
data/raw/                scarichi grezzi per data
data/revisione/          il testo del redattore prima e dopo il revisore, per giorno (per la redazione)
data/redazione/          decisioni.json: il registro delle decisioni di Mike, copiato ogni mattina prima della corsa
redazione/stato.py       lo stato della redazione di TMB per un giorno, ricavato dai file della corsa (sola lettura)
redazione/aggiorna.py    prepara lo stato da scrivere nell'archivio della redazione (lo usa la routine che la tiene aggiornata)
redazione/carte.py       le carte sulla scrivania di ogni agente: il suo lavoro del giorno in testo, per quando Mike gli parla;
                         più l'edizione com'è uscita (`uscita`) e tutti i suoi testi (`passi`), uguali per tutti
redazione/cantiere.py    il cantiere: le notizie uscite dopo l'edizione, su cui la redazione lavora in avanti (feed in memoria,
                         niente in data/); lo lancia la routine del cantiere ogni due ore
redazione/muro.py        i dati del muro delle notizie della redazione: la mappa (sedi delle testate, origine delle notizie),
                         la borsa, le discussioni, i canali; una testata nuova va aggiunta a SEDI
redazione/src/           la pagina della redazione, a pezzi; redazione/costruisci.py li compone in redazione/app/redazione.html
                         con lo stato del giorno (mai modificare a mano il file composto)
docs/redazione/          la redazione virtuale: progetto, mappa dei dati, ricerca, prove
data/briefs/             le edizioni scritte — l'archivio locale, fonte di verità per push.py
data/threads.json        il registro dei fili: slug, etichetta, nota, apertura, chiusura
data/facts.json          il registro delle metriche: chiave, etichetta, unità, nota
data/sources.json        le fonti: stato, da quando, perché, ultima riprova
data/taste.json          l'ultimo scarico dei voti + le regole ricavate + data del briefing
data/radar_topics.json   i temi del radar e il loro stato (nuovo, in prova, confermato…)
data/social/             le discussioni raccolte per data
data/missed/             i candidati al ripescaggio, per data
data/lab/                cosa ci fa la gente con i modelli, per data
data/verify/cache.json   gli articoli già letti da verify.py, per un mese
data/eco/                le risposte di Google/Bing News per giorno, riusate da verify.py
data/social/manual.md    dove incolli a mano i link da X e affini (anche quelli su GTA VI)
data/gta/                il dossier del giorno e la sezione scritta dall'agente (<giorno>-sezione.json)
app/                     output generato, non modificare a mano
```
