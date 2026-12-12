<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

## La redazione di TMB (non fa parte della corsa)

Dal 12 novembre 2026 si costruisce **la redazione virtuale**: una stanza in 3D dove gli agenti della
corsa hanno una scrivania e un nome (Olivia la regia, Tobia il lettore, Ettore il redattore, Ivo il
revisore, Lea la visualista, Ada, Rita, Vito, Zeno) e Mike, il direttore creativo, entra dal Mac,
guarda e parla con loro. Dal 14 novembre 2026 sono in **quattro gruppi di lavoro** attorno alla regia
di Olivia: l'edizione (Tobia, Ettore, Ivo, Nora), le schede (Ada, Rita, Vito, Dario), il design (Lea,
Bruno), l'archivio (Zeno, Clio). **Nora, Bruno, Dario e Clio non sono agenti con un modello**: sono
la faccia di quattro passi che nella corsa fanno gli script (la verifica con `verify.py` ed `eco.py`,
le foto con `images.py`, le discussioni con `social.py` e `lab.py`, la memoria con `threads.py`,
`claims.py`, `facts.py` e `missed.py`). Le decisioni che Mike prende parlando con loro arrivano
alla regia, che quegli script li lancia (`pipeline/decisioni.py` le elenca fra le sue). È un'interfaccia sul lavoro della corsa: **la corsa non la lancia, non la
legge e non la aspetta**. Tutto sta in `docs/redazione/` (si parte da `progetto.md`) e in
`redazione/`. Per lei la corsa lascia due cose in più, senza costo: `pipeline/revisione.py` archivia
il testo prima e dopo il revisore in `data/revisione/<giorno>.json`, e `pipeline/costo.py` salva in
`data/corse.json` l'inizio e la fine di ogni agente e l'ora dei passi. Se uno dei due archivi non si
riesce a scrivere, la corsa va avanti.

**Le decisioni di Mike.** Quando Mike parla con un agente nella redazione e fissa qualcosa, la
decisione finisce nel **registro**: la collezione `decisioni` nell'archivio della pagina
(https://claude.ai/artifact/1bbSgKiM4HHmx2zTxUWhDK). Una sessione di lavoro la legge con lo
strumento `ArtifactData` (`action: "list"`, `collection: "decisioni"`). Ogni decisione ha `agente`,
`tipo` (`preferenza`, `regola`, `incarico`), `testo`, `quando`. **Dal 15 novembre 2026 la corsa le
legge da sola** (vedi *Le decisioni di Mike* nella procedura): preferenze e regole arrivano a chi
fa quel mestiere; un `incarico` è lavoro per una sessione di sviluppo, e si fa solo se Mike lo
chiede. **All'inizio di una sessione di lavoro sulla redazione o sulla corsa, leggi il registro e
di' a Mike se ci sono incarichi aperti.**

**Chi risponde a Mike ha davanti l'edizione com'è uscita** (15 novembre 2026). Mike aveva detto a
Ivo «spesso scrivi "parafrasi: …", togli»: le voci le scrive Ettore, Ivo sulla scrivania aveva solo
le sue correzioni, non ha capito e non ha fissato niente. Da allora lo stato porta due cose in più
(`redazione/carte.py`): `uscita`, il quadro dell'edizione come si legge nell'app, con accanto a
ogni pezzo chi lo scrive, che va a tutti; e `passi`, tutti i testi uno per uno, dentro cui la
pagina cerca le parole degli ultimi messaggi di Mike (`cercaPassi` in `redazione/src/82-parla.js`)
per mettere davanti a chi risponde i passi trovati. E **una decisione può andare a un collega**:
chi risponde scrive «DECISIONE [regola] per Ettore: …», la pagina la salva per Ettore (`agente`) e
segna con chi Mike stava parlando (`da`). Se Mike dice che una cosa detta in redazione non ha
funzionato, si sistema tutta la catena, fino alla regola scritta che la causa.

**La redazione lavora in avanti** (16 novembre 2026, Mike: «l'ufficio dovrebbe lavorare in avanti… sta costruendo la
prossima edizione. Piuttosto sono io che li interrogo sull'edizione passata»). Fino a quel giorno ogni scrivania
parlava solo dell'edizione uscita, con resoconti lunghi. Ora:

- **Il cantiere** (`redazione/cantiere.py`): le notizie VERE uscite dopo la raccolta del mattino, lette dai feed in
  memoria (non scrive niente in `data/`, non fa parte della corsa). Toglie quello che abbiamo già dato, unisce le
  testate sullo stesso fatto, divide per reparto (notizie Apple, AI, LAB, concorrenza, Games, Scienza, GTA VI, radar,
  discussioni) e distingue le notizie **nuove** dalle **riprese** (`seg`: un'altra testata che dà adesso una notizia
  uscita da noi stamattina). Sta nell'archivio della pagina, documento `stato/cantiere`.
- **Il lavoro di ognuno** (`redazione/src/79-cantiere.js`): dal cantiere ogni persona prende le sue voci e ne fa il
  compito di adesso, con da quanto ci lavora e cosa viene dopo; ogni tanto passa al compito successivo, ognuno col
  suo passo. Vero è il materiale (titolo, testata, ora, quante testate); il gesto è verosimile, e **nessuno ne
  inventa l'esito** («mi hanno confermato» non si dice mai). Se per un reparto non è arrivato niente, aspetta e lo dice.
- **Come rispondono**: da colleghi interrotti mentre lavorano, una-tre frasi, il lavoro di ADESSO per primo.
  Dell'edizione di stamattina parlano solo se Mike chiede (un dato, una conferma, un chiarimento, una modifica).
- **La scheda** è essenziale: «Parla con», di cosa si occupa, cosa fa adesso (da quanto, e poi), e **una domanda sola
  per Mike**, detta da collega (`domande` in `redazione/stato.py`: nasce dai post-it, cioè da cose davvero aperte).
  Chi ha una domanda ha **un pallino rosso che pulsa** accanto al nome; si spegne quando Mike risponde e la risposta
  finisce nel registro. Niente più elenco dei gesti né resoconto: quello si chiede a voce.
- **«Direttore», e il lei** (16 novembre 2026, Mike: «mi devono dare del lei, devono essere attivi, propositivi,
  attenti, precisi, non perdersi in centomila righe, un po' più umani, veri, sinceri»). Tutti chiamano Mike
  «Direttore» e gli danno del lei. Chi ha una questione aperta **parla per primo** quando Mike apre la conversazione
  (`primaBattuta` in `82-parla.js`: il saluto dell'ora, due parole di scusa, la questione). **I nomi nella stanza si
  accendono solo per chi ha qualcosa da dire o da chiedere**, col pallino rosso, e sotto il mouse: non più da soli
  quando uno cambia attività, e niente pallini colorati prima dei nomi. Dopo che Mike ha risposto, per quel giorno
  il nome si spegne anche se la decisione non è ancora nel registro.
- **La routine del cantiere** è «The Morning Brief — la redazione: il cantiere» (`trig_01RDj8xBmjZ2Fv8ottXhwcWW`,
  prompt in `routine/redazione-cantiere.md`), accesa il 16 novembre 2026 col sì di Mike: ogni due ore dalle 6:40 alle
  22:40 (in UTC `40 5,7,9,11,13,15,17,19,21 * * *`: con l'ora legale si sposta di un'ora, e va bene lo stesso). Stesso
  ambiente e stessi strumenti della routine del registro, nessun connettore. Rifà il cantiere, traduce i titoli inglesi
  e scrive `stato/cantiere`; non fa commit e non tocca il repository. La pagina ascolta quel documento e cambia lavoro
  senza ricaricare. Se la routine si ferma, la redazione resta sull'ultimo cantiere; senza un cantiere dell'edizione
  del giorno lo dice («oggi il cantiere non è arrivato») e resta sulle carte di stamattina. A mano dal Mac:
  `python3 redazione/cantiere.py`, poi `--tradotti`, poi la scrittura nell'archivio.

**La routine che tiene tutto collegato** è «The Morning Brief — la redazione: registro e
modellino» (`trig_01KDe8UemP2NtpCnuZwnZsQE`, prompt in `routine/redazione-registro.md`), alle
04:15, 05:15 e 06:15 UTC: copia il registro in `data/redazione/decisioni.json` prima della corsa
e, a corsa finita, scrive lo stato del giorno nell'archivio della pagina (`stato/corrente`), da cui
il modellino si aggiorna da solo. **Se si sposta l'orario della corsa del mattino, va spostata
anche lei**: un giro prima dell'inizio, uno dopo la fine. Dettagli in `docs/redazione/diario.md`.
