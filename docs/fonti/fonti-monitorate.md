<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

## Fonti monitorate

**Primarie** (parlano di rado, ma è la parola di Apple e chiude i rumor invece di aprirne):
Apple Newsroom · Apple Developer

**Redazionali**: 9to5Mac · MacRumors · BGR · Macitynet · iSpazio · Tom's Hardware IT ·
The Verge · AppleInsider · iClarified (questi due dal 5 novembre 2026, iClarified in prova fino
al 19). The Verge passa dal feed Apple (`/rss/apple/index.xml`), che copre più di due giorni;
MacRumors dà sempre 20 voci e `fetch.py` completa la finestra con la sua mappa delle notizie
(`MAPPE`). Le motivazioni stanno in `docs/fonti/2026-11-05.md`.

**Larghe** (non parlano di Apple: sono la materia prima delle sonde del radar):
Ars Technica · TechCrunch

**AI** (i laboratori quando parlano in prima persona, più chi li segue di mestiere):
OpenAI · Google DeepMind · The Decoder · TechCrunch AI · Ars Technica AI ·
MIT Technology Review AI

> **Anthropic non ha un feed.** Il sito non espone RSS a nessun indirizzo noto: provati
> `news/rss.xml`, `rss.xml`, `feed.xml`, `index.xml`, tutti 404 al 9 agosto 2026. Passa
> dalle sei fonti qui sopra, che la coprono tutte, e dai suoi annunci quando finiscono su
> Hacker News — che è come li ha trovati `missed.py` la prima volta. Se un giorno aprono
> un feed, va aggiunto al `SEED` con `tier: "ai"`.

**LAB** (cosa ci fa la gente con i modelli, per lo strato LAB della sezione AI):
Simon Willison · One Useful Thing (Ethan Mollick) · Latent Space · Anthropic cookbook (i
commit su GitHub) · Matt Wolfe (YouTube) · AI Explained (YouTube). Provate e scartate il
6 settembre 2026 perché senza feed: Ben's Bites, The Neuron, Every.to.

**Banco** (la concorrenza e chi la prova, per la sezione *Sul banco*): DDay.it · HDblog ·
GSMArena · Android Authority · Andrea Galeazzi (YouTube) · MKBHD (YouTube)

I due canali YouTube passano dal feed Atom pubblico, che non richiede chiave:
`youtube.com/feeds/videos.xml?channel_id=UC…`. L'id del canale si ricava dalla pagina del
canale cercando `channelId` nell'HTML — l'handle `@nome` da solo non basta.

**In panchina**: Wired Italia, dal 9 agosto 2026 — feed fermo al 1° luglio. Si riprova
da sola ogni sette giorni con `--retest`.

L'elenco che comanda è `data/sources.json`; `SEED` in `pipeline/sources.py` serve solo a
ricordare gli indirizzi e a far entrare le fonti nuove. Il candidato italiano più pulito
emerso da `--discover` è Il Post — Tecnologia: poco volume, ma verificato.
