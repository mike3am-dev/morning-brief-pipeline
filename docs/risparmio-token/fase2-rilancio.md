# Perché la corsa pesa ancora ~50% a settimana, e cosa si può tagliare (10 dicembre 2026)

Mike ha chiesto: la corsa del mattino gli costa il 6% di piano a botta, 7 giorni su 7 è quasi il 50%
settimanale. Vuole scendere al 25%. Studio quello che vedo da qui, propongo le leve, chiedo il via
prima di toccare la pipeline in produzione.

## 1. Cosa confermano i numeri

`costo.py --confronto 2026-11-27`: le 14 corse da fine novembre a oggi pesano in media **26,4 M
token riletti**, 26 minuti, 174 passi — contro 36,1 M delle 56 corse precedenti. La Fase 1 del
piano di risparmio (documentata in `decisione.md`, mai aggiornata da allora) prevedeva un
«probabile» di 25 M riletti/giorno: ci siamo, quasi esattamente.

La sola sessione di regia (`principale`, cioè questa conversazione) pesa **78 passi e 15,7 M
riletti in media**: più della metà del totale. È lì che si rilegge tutta la conversazione a ogni
passo — raccolta, sezioni, attesa degli agenti, correzioni di `lint`/`verify`/`qualita`, le code di
pubblicazione. Il conto del 6%/giorno torna: è quasi tutto in questa sessione sola.

**La Fase 2 era già stata progettata e non è mai stata accesa.** `decisione.md` (6 novembre)
proponeva un sottoagente «cronista» che scrive banco, social, radar e ripescaggio (oggi li scrivo
ancora io, in regia, leggendo i file già pronti in `/tmp/corsa/`), stimando un taglio della coda da
~68 a ~38 passi e dei riletti della regia di altri 6-9 M/giorno. La condizione per accenderla era
«cinque corse pulite in Fase 1 e una prova a vuoto»: le corse pulite ci sono da settimane, la prova
a vuoto no.

## 2. Cosa non vedo da qui

Il cantiere della redazione (`trig_01RDj8X...`) gira **9 volte al giorno**, il registro
(`trig_01KDe8U...`) **3 volte**: sono sessioni separate, ciascuna paga da sola il costo fisso di
avvio (CLAUDE.md da solo è ~34.000 token, più sistema e strumenti) anche per un compito piccolo.
Da questa sessione non vedo il loro consumo reale — `costo.py` traccia solo la corsa principale.

Il conto quadra già con la sola corsa del mattino (6%/giorno × 7 ≈ 42%, «quasi il 50%» che Mike
riporta), quindi il cantiere e il registro probabilmente pesano relativamente poco in proporzione
— ma è una deduzione, non una misura. Vale la pena controllarlo sul pannello d'uso di Claude,
filtrando per nome di routine, prima di decidere se vale la pena ridurne la frequenza.

`Centesimo: quotazione AAPL` e `Cineteca — rassegna` non sembrano appartenere a TMB (nomi e
progetti diversi): li lascio fuori da questa pulizia salvo diversa indicazione.

## 3. Le leve, in ordine di rischio

1. **Accendere la Fase 2 (cronista).** È già scritta sulla carta, stessi autori e stessi comandi
   della regia, nessun cambio di prosa o di agenti già in produzione (redattore, revisore,
   visualista, ai, schede, gta non cambiano). Stima: -20/25% sui riletti della regia. Va provata
   su un'edizione passata in un ramo, senza push, prima di entrare nella routine vera.
2. **Smettere di rincorrere a mano le soglie morbide quando manca davvero il dato.** Oggi ho speso
   una decina di passi extra per recuperare due soglie dure (terza testata sul ricorso Spotify,
   seconda voce sull'approfondimento di Grenoble, foto per una voce LAB) e ne ho lasciate
   correttamente due aperte per mancanza di materiale. È la cosa giusta da fare, ma posso essere
   più severo: se la causa è un dato che oggi non c'è, pubblico e vado avanti invece di cercarlo.
   Costo: zero rischio, un po' di disciplina editoriale in più.
3. **Alleggerire CLAUDE.md.** Il file è cresciuto da ~28.000 a ~34.000 token da inizio novembre
   (31 note datate del tipo «il 2 ottobre Mike ha detto…» ancora dentro il testo operativo), e lo
   ricarica per intero ogni sottoagente: 7 avvii al giorno nella sola corsa (lettura, ai, schede,
   gta, redattore, revisore, visualista). Spostare il diario storico in un file a parte (consultabile,
   non nel percorso caldo) e tenere in CLAUDE.md solo le regole correnti taglia qualche milione di
   token al giorno, moltiplicato per 7 avvii. **Non è** la proposta già scartata di dividere
   CLAUDE.md per argomento (quella sì rischiosa, bocciata il 6 novembre): qui si toglie solo la
   cronaca, le regole restano tutte, intere, uguali per tutti.
4. **Verificare e, se serve, diradare cantiere e registro.** Da fare dopo aver controllato il
   pannello d'uso reale: se il cantiere pesa quanto sembra pesare poco, non vale la pena toccarlo;
   se pesa più del previsto, ogni due ore (9×/giorno) è probabilmente più di quanto serva per un
   lavoro «in avanti» che Mike consulta a voce, non legge come un report.

## 4. Per arrivare al 25%

Le leve 1+3 insieme puntano a un taglio reale sulla regia, nell'ordine del 30-40% dei suoi riletti;
non è automaticamente un dimezzamento del totale settimanale, perché lettura, redattore, revisore e
visualista restano quello che sono (e **non vanno toccati**: comprimere la lettura o cambiare
redattore/revisore costa qualità per un risparmio piccolo, già scartato il 6 novembre). Il salto
fino al 25% dipende anche da quanto pesano davvero cantiere e registro, che da qui non vedo.

**Non tocco niente senza il tuo sì**: è la pipeline che pubblica da sola domattina alle 6:30. Se
vuoi, comincio dalla leva 1 (Fase 2), provandola su un'edizione vecchia in un ramo separato, senza
push e senza toccare la routine finché non l'hai vista funzionare; in parallelo mi dici cosa dice
il pannello d'uso su cantiere e registro così affiniamo la leva 4.
