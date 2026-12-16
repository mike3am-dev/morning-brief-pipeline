<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

## Manutenzione delle fonti (una volta a settimana, il lunedì)

Dal 9 novembre 2026 la fa una routine in cloud, col prompt in `routine/fonti-settimanale.md`:
lancia i controlli qui sotto, giudica, applica da sola solo quello che è sicuro e reversibile, e
scrive il rapporto in `docs/fonti/AAAA-MM-GG.md` con le decisioni da prendere in cima.

```bash
python3 pipeline/feedcheck.py
```

Prima di cominciare, `python3 pipeline/decisioni.py --per fonti`: se Mike ha fissato qualcosa sulle
fonti parlando con Zeno nella redazione, sta lì (vedi *Le decisioni di Mike*).

Misura ogni feed su due assi che a occhio non si vedono: quanto arriva **primo** e quanto
**insegue** (stessa notizia, ore dopo qualcun altro), e quanti dei suoi articoli finiscono
davvero in edizione. Un feed può essere vivissimo e inutile — se ripubblica in ritardo
quello che hanno già dato gli altri è eco, non una fonte, e va tolto: costa lettura e non
aggiunge niente.

Il verdetto in fondo (`TIENI` · `SORVEGLIA` · `PANCHINA`) è una proposta, mai
un'esecuzione, e non si decide mai sotto le due settimane di dati.

### La panchina

**Una fonte non si cancella.** Se smette di servire va in panchina: esce dalla raccolta
quotidiana ma resta scritta in `data/sources.json` con la sua data e il suo motivo, e
ogni sette giorni si riprova.

```bash
python3 pipeline/feedcheck.py --bench "Wired Italia" --reason "fermo da 39 giorni"
python3 pipeline/feedcheck.py --retest      # riprova quelle scadute
python3 pipeline/feedcheck.py --restore "Wired Italia"
```

`--retest` scarica il feed e guarda tre cose: se risponde, se ha ripreso a pubblicare, e
se porta roba che le nostre fonti attive non hanno già dato. Se ne trova almeno un paio,
propone di rimetterla in campo. Altrimenti aspetta un'altra settimana. Un giornale che
cambia direzione, un feed spostato, un sito rinato: succede, e la panchina è quello che
permette di accorgersene senza tenerselo in casa nel frattempo.

Il rapporto normale mostra in fondo chi è in panchina e a chi tocca la riprova.

Per il verso opposto — cosa non stiamo leggendo:

```bash
python3 pipeline/feedcheck.py --discover
```

Prova una ventina di fonti candidate e per ognuna misura quanto è nel perimetro Apple e
quanta roba porta che le nostre non hanno già dato. **Attenzione al punteggio**: premia il
volume, quindi una fonte primaria che pubblica due volte a settimana finisce in fondo pur
valendo più di un sito che ne sforna venti al giorno. Guarda `quota` insieme a `punti`.

Le fonti con `QUIET` in `fetch.py` (le due ufficiali Apple) tacciono per settimane senza
che sia un problema: il campanello suona solo dopo tre.

---

<!-- Spostato da CLAUDE.md il 16 dicembre 2026 per risparmiare token: ogni passo di ogni agente rilegge CLAUDE.md. Il testo è identico all'originale. -->

Lo stesso giorno, due correzioni alle fonti: il feed ufficiale dei rilasci Apple («Apple
Developer Releases», girone primaria: ogni iOS/macOS, beta o finale, entra nel grezzo) e la
pagina 2–3 dei feed troncati per profondità (iSpazio ne dava 10, cioè poche ore nelle serate
piene). `fetch.py` segnala «feed troncato» per quelli che non si possono sfogliare: MacRumors
e The Verge, per ora.

