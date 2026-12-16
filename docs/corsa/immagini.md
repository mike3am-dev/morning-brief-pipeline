<!-- Spostato da CLAUDE.md il 16 dicembre 2026 per risparmiare token: ogni passo di ogni agente rilegge CLAUDE.md. Il testo è identico all'originale. -->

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

