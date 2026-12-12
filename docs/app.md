<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

## Quando cambia l'app (non ogni giorno)

Solo se hai modificato `pipeline/template.html`:

```bash
python3 pipeline/build.py && python3 pipeline/publish_site.py
```

`publish_site.py` copia il file in `site/index.html` e lo carica da solo su GitHub
(repository `mike3am-dev/morning-brief`, API Contents). Per autenticarsi prova prima
`GITHUB_TOKEN` in `.env.local`, e se manca usa il login della CLI `gh`, che su questo Mac
è quello di `mike3am-dev` (scope `repo` e `workflow`): oggi è la strada in uso, e non c'è
nessun token da tenere aggiornato.

**Tutto vive sull'account `mike3am-dev`** dal 6 settembre 2026: prima stava su
`c4gv4kf4d7-dev`, un account condiviso, e il Mac non aveva diritto di scrittura sulla
pipeline. I due repository sono `morning-brief-pipeline` (questa cartella: ci gira la
routine delle 7:00) e `morning-brief` (un solo file, `index.html`: **è l'app**, servita da
GitHub Pages — non è un doppione e non si cancella).

**Solo `mike3am-dev`, nessun altro account.** The Morning Brief non tocca e non passa da
altre identità GitHub: né account condivisi, né organizzazioni, né connettori di terzi.
Prima di scrivere qualsiasi cosa su GitHub, una corsa in cloud verifica con chi è
autenticata:

```bash
curl -sS -H "Authorization: Bearer $GITHUB_TOKEN" https://api.github.com/user
```

Se il login che torna non è `mike3am-dev`, **non si spinge niente da nessuna parte**: non si
cerca un'altra strada, non si apre una pull request da un altro account, non si crea un
repository di appoggio. Si ferma, si dice a Mike qual è l'identità sbagliata che ha
risposto, e l'edizione del giorno resta comunque pubblicata su Supabase — quello è il
canale che conta per l'app. Il 12 settembre 2026 la sessione in cloud si è trovata il
connettore GitHub autenticato come `8BitStudios-dev`, senza diritto di scrittura qui: il
commit della continuità è stato consegnato a mano e applicato dal Mac.

Lo script salta il caricamento se online c'è già lo stesso file, e distingue gli errori:
401 token scaduto, 403 permessi mancanti. In ogni caso il ripiego è il caricamento dal
browser (Add file → Upload files). `--local` copia in `site/` senza toccare la rete.

**Da una sessione in cloud** l'API Contents è bloccata dal proxy (403 «Write access to this GitHub
API path is not permitted»): si clona `mike3am-dev/morning-brief`, si copia `site/index.html` in
`index.html` e si spinge su `main` con git, firmando il commit `Claude <noreply@anthropic.com>`,
mai con l'email di Mike (11 novembre 2026).

Le edizioni quotidiane **non** richiedono niente di tutto questo: viaggiano sul database.

### Perché non Supabase

Supabase serve HTML come `text/plain` alle navigazioni da browser, su `*.supabase.co` —
misura anti-phishing, valida sia per Storage sia per il gateway delle Edge Functions, e non
aggirabile. Attenzione al modo in cui si verifica: **curl riceve `text/html`, un browser no**.
Un controllo fatto solo con curl dà un falso positivo. La Edge Function `app` e il bucket
`brief-app` sono resti di quel tentativo: inutilizzati, si possono eliminare.

---


## L'account condiviso con i colleghi

Dal 15 novembre 2026 tre colleghi di Mike leggono l'edizione con un utente Supabase dedicato,
una mail e una password che si passano fra loro. **Diario, stelline, «Più tardi», appunti,
esporta/importa e «Non mi interessa» restano solo sull'account di Mike** (Mike: «tutto quello
che non ha senso, solo nel mio account»): l'app confronta l'utente con `owner_id` di
`supabase/config.json` (che `build.py` ora le passa) e, se è un altro, accende la classe
`html.ospite` e spegne `NOTES` in `boot()`. L'ospite legge tutto il resto, comprese le sezioni
cucite su Mike («Se te lo fossi perso», «Di cosa si parla»): per ora va bene così. Se l'app non
conosce il proprietario, nessuno diventa ospite. La taratura non cambia: `taste.py` legge solo
`owner_id`. Le iscrizioni libere su Supabase vanno tenute chiuse.

## Come funziona la sincronizzazione

Local-first. Ogni modifica va prima in `localStorage`, marcata `dirty`, e viene spinta su
Supabase entro un paio di secondi. In lettura l'app chiede solo le righe con
`updated_at > lastPull`. In conflitto vince la scrittura più recente, con una sola eccezione:
una modifica locale non ancora spinta non viene mai sovrascritta da una lettura.

**Le edizioni: oggi subito, l'archivio quando serve** (2 dicembre 2026). All'apertura l'app scarica
solo l'edizione più recente (`loadBriefs`); l'archivio arriva a pezzi da quattro solo quando si apre
Archivio, Cerca o Più tardi, o una notizia di un altro giorno (`caricaArchivio`). Prima scaricava
tutto in una richiesta sola: dal 17 novembre un'edizione pesa circa un mega (le foto delle schede),
l'archivio una ventina, e il 2 dicembre la richiesta è andata oltre il tempo di Supabase — Mike
fermo alla copia del giorno prima, l'account dei colleghi vuoto. Riaperta senza ricaricare, l'app
ricontrolla l'edizione di oggi al massimo ogni mezz'ora. Il fronte della scheda AI e i «Segue» si
ricavano dall'archivio che il telefono ha già in copia: senza, mostrano solo quello di oggi.

Offline l'app funziona lo stesso — legge dalla cache e accumula le modifiche, che partono
appena torna la rete. Il pallino nella testata dice lo stato: verde sincronizzato, blu in corso,
grigio offline, rosso errore.

## L'impaginato del Duo

Fra 601 e 1.039 punti di larghezza — lo schermo interno di iPhone Duo, in verticale e in
orizzontale, e per giunta l'iPad mini in verticale — la scheda **APPLE** è lista a sinistra
e notizia a destra, come Mail su iPad (31 ottobre 2026, chiesto da Mike, che il Duo ce
l'ha). Sotto i 600 resta il telefono, dai 1.040 le colonne del Mac: lì non cambia niente.
Solo la scheda APPLE, per scelta: AI e le rubriche restano a colonna unica.

Il codice è il modulo `Reader` in `pipeline/template.html`. Tre cose da sapere prima di
toccarlo:

- **La notizia si sposta, non si copia.** Corpo e pulsanti passano nel pannello e tornano
  nell'`<article>` quando ne scegli un'altra. Così approfondimento e appunti sono
  gli stessi oggetti, e i segnali di lettura — che si agganciano all'`<article>` con i
  pulsanti — contano una volta sola: il pannello è anch'esso un `<article>`.
- **Aprire e chiudere il telefono non perde il punto.** La notizia aperta a telefono
  chiuso finisce nel pannello quando lo apri; quella nel pannello resta aperta nella lista
  quando lo chiudi.
- **All'apertura il pannello mostra la prima pagina** (vedi sotto), non una notizia: niente
  conta come aperta né come tempo di lettura finché Mike non tocca qualcosa. Altrimenti la
  taratura crederebbe che la prima notizia la legge sempre.

**La prima pagina** (1 novembre 2026). Aprendo il Duo, l'apertura del telefono — pallini,
data, i tre titoli, l'intro — si prendeva tutta la prima schermata prima della prima notizia,
e Mike l'ha bocciata. Sul Duo quell'apertura non c'è più: la colonna di sinistra parte subito
con l'indice, in cima la voce **Prima pagina**, e il pannello di destra, finché non scegli una
notizia, mostra la prima pagina dell'edizione (`frontPage`): la data in grande; la fila dei pallini, uno per notizia, spenti quelli già letti; la
notizia d'apertura con il **sottopancia** televisivo sulla foto (fascia gialla, titolo su
nero — è un programma del mattino, e il riferimento grafico è la sua sigla); seconda e terza
affiancate; il quadro della giornata con la prima frase in nero. Ogni tocco apre la notizia
accanto; «Prima pagina» a sinistra ci riporta. La prima pagina non porta pulsanti né segnali:
non conta come lettura, e ha preso il posto dell'anteprima della prima notizia. Sul pannello
stretto (Duo in verticale) il sottopancia scende sotto la foto. Telefono e Mac non cambiano.

**Lo stile della lista**, seconda versione (1 novembre 2026, sera). La prima — pallini numerati
colorati, titoli in condensato sottile, il tag sotto — Mike l'ha trovata piccola, poco
leggibile, anonima, e con i colori che non tornavano (pallino giallo, tag rosso, barra
arancione sulla stessa voce). Ora:

- **due sezioni**: «In primo piano», le prime cinque (quelle con l'approfondimento), con la
  foto quadrata accanto al titolo; «In breve», le altre, solo testo;
- **i titoli nel carattere di sistema**, pieno e grande (semibold nelle prime cinque, medium
  nelle brevi): il condensato resta alle testate;
- sopra ogni titolo **il reparto** (Mac, iPhone, Mercato…): niente numeri, niente
  confermato/analisi/dati. Il giallo «rumor» resta, perché è un avvertimento;
- **un colore solo**: l'arancione di «sei qui», come la scheda attiva in testata — la barra
  verticale sulla voce aperta, il reparto che diventa arancione, e lo stesso reparto in
  arancione come occhiello del pannello. Niente fondo campito.

**Le sezioni sotto le notizie** prendono sul Duo una forma ciascuna, dal materiale che
portano (Mike: «così proprio scarne», 31 ottobre 2026): il **radar** è una griglia di
segnali a due colonne sotto barre blu, con il tema come occhiello (e la prima voce larga
quando sono in numero dispari); **sul banco** affianca alla cosa il foglietto giallo «Al
banco» con il campo `perche`; **se te lo fossi perso** mette il «quando» in grande sulla
barra arancione, come una linea del tempo; **nelle discussioni** sono fumetti campiti su due
colonne. Nel pannello non c'è la barra «Chiudi / Prossima notizia» dell'approfondimento: la prossima
si sceglie a sinistra, e Mike ha scartato anche una «Prossima» in fondo al pannello. Il margine della pagina sul Duo è 20 punti (`--gutter`), non il 4,5% pensato per
il Mac. Telefono e Mac restano a colonna di righe.

**Lo zoom non lo inganna.** Con la pagina rimpicciolita (Safari al 75%) il Duo dichiara più
di 1.040 punti e prendeva le colonne del Mac: è successo il 1 novembre 2026. Da allora
`Reader` guarda anche lo schermo, che lo zoom non cambia: uno schermo touch largo fra 601 e
1.039 punti nel verso in cui lo tieni è il Duo a qualunque zoom, e la classe
`html.duo-forzato` spegne le colonne del Mac.

**Il Duo aperto in verticale** ha un po' d'aria in più in cima alla testata (`.np-inner`, 2,6rem):
sotto la barra di sistema iOS sfuma il bordo alto della pagina, e il giorno a destra del logo
usciva «mezzo sfumato» (4 novembre 2026). Solo `(orientation:portrait)` fra 601 e 1.039 punti.
L'altezza che la barra di sistema occupa in cima (circa 96 punti sul Duo) è di iOS: la pagina
non ci disegna, e la barra delle sezioni, quando si scorre, si ferma sotto.

**Il Duo chiuso** (3 novembre 2026). Lo schermo esterno è largo circa 562 punti, quindi sta
nel telefono (sotto i 600). Lì, nella Magazine: il timbro con giorno, data e tre pallini sta a
destra del logo come sul Duo aperto, la plancia sotto a tutta larghezza con più aria, le righe
sottili (2 e 1 punto invece di 4 e 2); le sei pillole delle sezioni ci stanno tutte — si
rimpiccioliscono con la larghezza, il numero delle novità è un esponente, «Più tardi» è la
stellina, la lente passa nel menu come «Cerca»; la barretta di vetro dorme finché non cominci a
scorrere. Tutto dentro `@media (max-width:600px)`: **il Duo aperto non va toccato** (Mike: «è
perfetto, assicurati che nei cambiamenti non venga modificato alcunché»). All'apertura dalla Home
iOS a volte lascia la pagina qualche centimetro più giù fino al primo scorrimento: `assesta()` in
`MagNav` fa da sé quello scorrimento di un punto.

Per provarlo nel browser del Mac: l'emulatore di larghezza non manda alla pagina l'evento
di ridimensionamento, quindi dopo aver cambiato misura serve
`window.dispatchEvent(new Event('resize'))`. Un telefono vero lo manda da solo.

## Note di stile

Riferimento dichiarato alla sigla di *The Morning Show* (Elastic, art direction Hazel Baird):
fondo osso, campiture piatte, campo di pallini, condensato pesante, quattro colori saturi con
ruolo semantico. Il marchio in testata è tutto giallo. Se tocchi lo stile, resta dentro
questo sistema.


**La testata della Magazine** (2 novembre 2026). Nella Magazine il nome del giornale è
in cima, grande, come una testata vera: i tre pallini, *The Morning Brief* **ricalcato sulla
sigla** — il carattere di sistema nel peso più pesante (largo e massiccio, non il
condensato), le righe strette, THE e BRIEF grandi metà di MORNING, la O sostituita da un sole
poco più alto delle maiuscole — con **la falce azzurra** dell'orizzonte: sottile ai lati e
piena al centro, scura ai bordi e chiara in mezzo, parte prima della M e finisce sotto la
I — il logo a sinistra e, a destra, centrati in altezza sul logo, i tre pallini e la data
come un timbro (il giorno grande, la data sotto; sul telefono scendono sotto il logo) —,
davanti al sole che all'apertura **le sorge dietro come un'alba vera**: parte nascosto
sotto l'orizzonte, sale in quattro secondi abbondanti e passa dall'arancione al giallo (un
ritaglio tiene nascosta la parte ancora sotto la falce mentre sale); subito sotto
la data, una volta sola; poi una riga nera spessa. Prima la Magazine sembrava chiamarsi
«2 novembre», e il nome stava appiccicato nell'angolo. La testata grande scorre via; nella
barra che resta in cima compare allora il marchio piccolo e le sezioni si spostano.

**Le sezioni sono pillole** col pallino del loro colore (Apple arancione, AI rosso, Games
viola, Scienza azzurro, Più tardi la stellina: un colore per scheda, mai due simili — 5
novembre 2026, Mike: l'arancione di Apple e il giallo di Games si confondevano), e una **pillola nera scivola**
sotto quella attiva; nella barra stretta si rimpiccioliscono. A destra tre pulsanti: la
**vista** (Classica / Magazine, con la sua icona — un elenco puntato o quattro quadrati), la
**lente**, e **il menu** di vetro col pallino della sincronizzazione: Tema, Archivio, Diario,
Esporta e Importa gli appunti, Esci, con le parole scritte. Il menu si apre sotto il pulsante
se c'è posto, altrimenti sale finché sta tutto a schermo. Nella Classica la testata resta
quella di sempre.

**La stellina vuol dire «Leggi più tardi»** (2 novembre 2026, Mike: «la clicco se mi
interessa e al lavoro quell'articolo lo devo riprendere»). Nella Magazine c'è la scheda
**Più tardi** subito dopo Scienza, col numero, e dentro le notizie messe da parte come schede
che si aprono a tutto schermo. Nella Classica restano i Salvati nei tre puntini.

**La plancia del mattino** (2 novembre 2026). Nella Magazine, a destra del logo sotto la
data, tre riquadri che fanno «dal vivo» («qualcosa che dia live, quasi dei widget, visto che
è un'edizione del mattino», Mike): **il meteo di Milano** — sempre Milano — chiesto a
Open-Meteo (gratuito, senza chiave) all'apertura e ogni venti minuti, con l'icona disegnata
che si muove (il sole che gira, la luna con la sua stella, le nuvole che passano, la pioggia e
la neve che cadono, il lampo, il vento che soffia) e il pallino rosso del dal vivo — la riga
sotto dice **la cosa che conta oggi**: se piove, nevica, c'è nebbia o temporale, quello; se no
la pioggia probabile dal 40% («Pioggia 65%»), poi il vento (oltre 30 km/h o raffiche oltre 50,
«Ventoso»); solo se non c'è niente, il cielo con minima e massima; **Apple in borsa**, la
chiusura con il triangolo e la variazione; **il prossimo**, giallo pieno, i
giorni che mancano al lancio o all'evento più vicino, che toccato apre la notizia. Il modulo è
`Plancia` in `pipeline/template.html`. Un riquadro senza dati non esce. Sul Duo in verticale e
sul telefono la plancia scende sotto il logo, a tutta larghezza.

**Lo stile della plancia è la sigla, non un cruscotto** (2 novembre 2026, sera: «tutti e 3 sono
proprio Claude style, li vorrei più TMB style»). Riquadri piatti, angoli quasi vivi, nessuna
ombra né vetro: il meteo è campitura blu col sole giallo della O del marchio, il prossimo è
giallo pieno col numero in condensato pesante, **la borsa in negativo rispetto alla pagina**
(nero sull'osso, osso sul nero): AAPL, la chiusura grande, sotto il triangolo con la
percentuale nel suo colore. Niente grafico — la curva in stile widget Azioni di iOS l'ha
bocciata la sera stessa: «solo il numero grande, la percentuale col triangolino e AAPL. Stop».
Tutti e tre con lo stesso passo: etichetta, numero grande, riga sotto. I tre
pallini della sigla non stanno più soli nell'angolo: sono **un timbro verticale accanto alla
data**, come la firma del giorno. Il logo sta un filo dentro dal bordo (la T non tocca
l'angolo) e centrato in altezza fra il bordo in alto e la riga nera.

**La vista Magazine** (2 novembre 2026). Mike ha letto Apple News+ e se n'è innamorato: lo
stile, la pulizia, il ritmo. Il pulsante in testata (quattro quadratini / tre righe) passa
dalla vista **Classica** — quella del 1 novembre, salvata nel tag git
`app-amata-2026-11-02` — alla **Magazine**. **Dal 3 novembre 2026 c'è solo la Magazine**
(Mike: «via il pulsante, da domani solo modern»): il pulsante non c'è più e l'app si apre
sempre lì. La Classica resta nel codice, spenta: `VISTA_PULSANTE = true` in
`pipeline/template.html` riaccende il pulsante e la riporta; il suo stato amato è nel tag
`app-amata-2026-11-02`. Quello che segue sulla Classica vale per quel giorno. Solo la
scheda APPLE. Cosa prende da News+ e cosa no:

- **Schede su carta** (`--paper`) sul fondo osso, angoli tondi, ombra leggera. Il fondo
  grigio freddo e il bianco puro di Apple restano ad Apple: l'osso e i pallini sono nostri.
- **Una costruzione sola**: la testata nel condensato (la sua «voce»), il reparto, il
  titolo, e **sotto le due-tre righe della sintesi, intere** — la cosa che a Mike piace di
  noi e che a News+ manca: troppo spazio vuoto. La testata è **chi l'ha detta per primo**,
  da sola: il campo `origine` (es. «Bloomberg»), senza «via 9to5Mac» (tolto il 2 novembre
  2026). In fondo il piede: **da quanto è uscita** («3 ore
  fa», dall'ora in cui l'ha data la prima delle nostre testate: Mike lo preferisce
  all'orario), i cinque pallini e **il numero delle testate**, e
  **solo la stellina**: appunti e «non mi interessa» stanno nella notizia aperta. Su un
  `RUMOR` non si scrive mai «parola di Apple», anche se `verify.py` ha trovato una
  dichiarazione: le due cose si contraddicono (2 novembre 2026). Il titolo di una notizia
  letta non si sbiadisce.
- **Il ritmo**: «In apertura» grande, due affiancate, **«L'ultima parola»** su campitura
  piena, «In primo piano» con una scheda orizzontale, **«Il punto»** in graziato, «In breve»
  in due colonne. Poi le sezioni di sempre (Sul banco, discussioni, ripescaggio, radar).
- **La notizia si apre a tutto schermo** e scivola da destra, con il tasto «‹ Edizione» di
  vetro (modulo `Sheet`): come il pannello del Duo, sposta corpo e pulsanti dell'`<article>`
  della lista, quindi approfondimento, appunti e segnali restano gli stessi. Le schede
  portano la loro barra dei segnali (`card-foot.tools[data-sig]`): «vista» si conta sulla
  scheda, «aperta» al tocco.
- **Nella notizia a tutto schermo l'approfondimento è già aperto**, parte della notizia, senza
  pulsante (2 novembre 2026). Non conta come «approfondita» (`d`): non è un gesto di Mike.
  **Si torna indietro anche col dito**: trascinando la notizia verso destra ricompare
  l'edizione; oltre un quarto di schermo, o con uno strattone, si chiude. Un gesto verticale,
  o sopra un grafico o un carosello, non la tocca.
- **Il capolettera**: la descrizione della notizia aperta comincia con la lettera grande
  arancione, come «Il punto» (in rosso) e il testo dell'approfondimento. Vale in tutte e due
  le viste.
- **«Il punto»** è solo titolo e testo, giustificato, su due colonne pari: i link alle notizie
  e la firma facevano un muro di parole, e che sia il commento lo dice già l'intestazione.
- **«Sul banco»** nella Magazine prende la forma delle schede, tutte della stessa altezza: il
  genere come occhiello col suo pallino, «Al banco» dentro la scheda su un velo giallo, non
  più il foglietto giallo accanto («sembra un'altra rivista», Mike).
- **Nessuna foto più alta di 320 punti o del 40% dello schermo**: una scheda sola a tutta
  larghezza con la foto sopra diventava una foto grande quanto il Duo (HomePod, 2 novembre
  2026). Per questo la quinta notizia è un'orizzontale a specchio della quarta.
- **Le schede normali hanno la foto sopra**, a tutta larghezza; **le brevi sono solo testo**
  (le fotine nell'angolo erano «orrende»). Nelle sezioni in fondo (banco, perso, radar) il
  piede ha **solo la stellina**.
- **Le tre sezioni in fondo hanno ciascuna la sua forma**, perché l'occhio le riconosca
  prima di leggere (2 novembre 2026): **«Se te lo fossi perso»** sta su una linea del tempo
  — un righello degli ultimi dieci giorni con i pallini arancioni dove cadono le voci
  (impilati se sono dello stesso giorno) e la data sotto, e a sinistra di ogni voce **la data
  in cui è uscita, come un foglio di calendario** («27 / ott»), non un numero; **il radar** è un radar — un quadrante scuro con i cerchi e il fascio
  blu che gira, ogni voce un puntino numerato che si accende quando il fascio ci passa, con
  la scheda accanto; **le discussioni** sono un pannello scuro con la barra coi tre
  pallini e le piattaforme, e ogni discussione è un post a sé con l'avatar della sua
  piattaforma (r/ arancione per Reddit, Y per Hacker News, X) — voci diverse, non un botta
  e risposta, che entrano una dopo l'altra.
- **Altre chicche della Magazine** (2 novembre 2026, scelte da Mike fra sette proposte):
  «In breve» si apre con **la scritta che scorre del telegiornale** (fascia nera, etichetta
  gialla «Ultim'ora» col pallino rosso — non «In breve», che è già il nome della sezione —, i
  titoli che passano piano a 90 px al secondo, si ferma solo mentre ci tieni il dito sopra e riparte
da dove era; il titolo toccato apre la notizia. Lo muove `tickerRun()` con `requestAnimationFrame`,
non un'animazione CSS: con `:hover`/`:focus-within` il nastro, su touch, restava fermo per sempre
dopo un tocco — 4 novembre 2026);
  **«L'ultima parola» si scrive da sola**, lettera per lettera come una mano che scrive
  (circa 36 millisecondi a lettera), poi il cursore giallo lampeggia e arriva il nome; in **«Se te lo fossi perso»** una testina
  riavvolge il righello da «oggi» all'indietro e ogni pallino si accende quando ci passa;
  **la stellina vola** dalla scheda fino alla pillola «Più tardi», che sobbalza; nelle
  **discussioni** ogni post è preceduto dai tre puntini «sta scrivendo»; la foto di **«In
  apertura» respira**, con uno zoom lentissimo come una ripresa in studio — e così **tutte
  le foto della Magazine**, ognuna col suo passo, tanto piano che se non ci fai caso non si
  vede. I foglietti **«Al banco» sono vivi**: «Al banco» si sottolinea da solo a pennarello
  rosso quando arrivi, il foglietto è un filo storto, e scorrendo la pagina ondeggia e
  l'angolo in basso si solleva, come col vento (la velocità dello scorrimento in `--wind`,
  sulla sola lista del banco). In «Se te lo fossi perso» niente «6 giorni fa»: la data è già
  a sinistra. Scartata la barra di lettura per «Il punto»: sta in una schermata, non si scorre.
- **Il vetro** che Mike ha amato in News+: la barretta galleggiante in basso che salta fra
  le sezioni e dice dove sei, il tasto indietro, il menu dei «•••».
- Le chicche restano: le schede salgono quando arrivano, la data e la citazione entrano
  come una banda, la stella scoppia.

Sul Duo la Magazine occupa tutta la larghezza (niente lista e pannello); le sezioni sotto
tengono la loro forma da Duo. Se la prova non convince, si torna alla Classica col
pulsante, e se Mike vuole togliere la Magazine del tutto si ripristina il template dal tag.

**Le chicche** (1 novembre 2026). Mike ha visto i pallini della prima pagina che entrano e il
sottopancia che scorre, e li vuole «qua e là in tutto l'editoriale, senza che risultino
troppo». Il modulo `Motion` in `pipeline/template.html` ha un linguaggio solo, preso dalla
sigla: le cose **entrano come una banda** da sinistra (il titolo dell'approfondimento, i
titoli di sezione), **si accendono come pallini** (i tre dell'approfondimento, i dieci di
«quanto gira», lo scoppio di colori quando salvi) o **salgono di poco** (la notizia che
cambia nel pannello, il corpo che si apre sul telefono, i numeri, le voci, le foto che
sfumano). I numeri dell'approfondimento contano da zero; la lineetta sotto le schede scivola
da una all'altra col colore della scheda; il cambio di tema si allarga a cerchio dal
pulsante. **I pallini delle sezioni nella Magazine sono vivi** (2 novembre 2026): un'onda del
loro colore parte e si allarga, come il «dal vivo» della plancia, ognuno col suo passo.
Accanto ai titoli di sezione non ci sono più i commentini («la notizia che pesa di più», «le
altre con l'approfondimento»…, «orrendi»): restano solo «il commento della redazione» e «il
resto, in due righe». Nella Classica restano. Regole: ogni cosa parte **una volta**, quando ha superato **un margine dal basso**
(il terzo inferiore dello schermo non conta: chi scorre piano leggendo, quando arrivava con
gli occhi trovava l'animazione già finita — Mike, 2 novembre 2026); quello che sta in fondo
alla pagina o alla notizia aperta, e lassù non sale mai, parte quando si arriva in fondo. Le
animazioni in loop (radar, Ultim'ora, foto che respirano, vento) non aspettano niente.
**L'impaginato c'è sempre, dal primo istante**: schede, foto, titoli, riquadri non aspettano di
essere visti per esistere (2 novembre 2026, Mike davanti a uno spazio nero sotto «Ultim'ora»:
«sembra non abbia caricato la pagina»). Aspettano solo le cose che ci stanno sopra — i
pallini, le sottolineature, la testina, i numeri che contano — e il testo che si scrive da
solo: «L'ultima parola» lettera per lettera e **«Il punto» parola per parola**, con la scheda
già al suo posto, lo spazio già tenuto e un cursore che lampeggia finché non ci arrivi; nelle
discussioni i post ci sono con il loro avatar, e il testo arriva dopo i tre puntini; con «Riduci movimento» non parte niente; un elemento in attesa è trasparente, mai
ritagliato (ritagliato del tutto, l'osservatore non lo vede mai e resta nascosto). Una
chicca nuova si aggiunge a quel linguaggio, non ne inventa un altro.
