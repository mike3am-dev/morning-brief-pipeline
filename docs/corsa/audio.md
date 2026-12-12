<!-- Spostato da CLAUDE.md il 12 dicembre 2026 per risparmiare token: CLAUDE.md si rilegge a ogni passo di ogni sessione. Qui il testo è identico all'originale. -->

### 3b. La voce degli approfondimenti — sospesa

**Dal 1 novembre 2026 la corsa non lancia `audio.py`.** Mike non ha mai usato *Ascolta*, e
il pulsante è stato tolto dall'app: produrre l'audio costava quattro minuti a corsa per
niente. Il modulo `Voice` dell'app e lo script restano, pronti: per riaccendere basta
rimettere un pulsante che chiami `Voice.play(brief, n)` e tornare a lanciare lo script qui.
Quello che segue racconta come funziona, per quel giorno.

```bash
python3 pipeline/audio.py   # sospeso: non lanciarlo nella corsa
```

Legge ad alta voce i cinque approfondimenti e ne fa file audio veri. **Dal 1 ottobre 2026 la
voce è Gemini** (Google AI Studio, modello `gemini-3.8-flash-tts`, voce «Kore»): Mike trovava
robotica la voce open source di prima (Piper «paola») e non vuole passare da Microsoft.
Serve la chiave `GEMINI_API_KEY`, in `.env.local` sul Mac e nell'ambiente della routine; il
livello gratuito basta. Un approfondimento è una richiesta sola, con un'istruzione di tono
da giornale radio (`GEMINI_STYLE`), scritta come un'unica frase che finisce con i due punti
e porta dritta al testo fra virgolette (`"Leggi con tono X: \"<testo>\""`) — è la sintassi
che Gemini TTS **non** legge ad alta voce. Scritta come paragrafo separato, Gemini la legge
come se fosse il primo paragrafo dell'approfondimento: è successo il 2 ottobre 2026, corretto
lo stesso giorno. Altre voci: `--voce aoede|leda|charon|puck`. Se la chiave manca o Gemini
non risponde, quell'audio si fa con Piper: non manca mai.

**Il campanello di chiusura** (dal 2 ottobre 2026): tre note in coda a ogni audio, Gemini o
Piper che sia — la richiesta di Mike per farlo sembrare davvero un'edizione radiofonica.
Sintetizzato in `append_jingle()`, non scaricato: tre toni puri con un filo di fade, nessuna
sigla esistente. Se cambi le note o i tempi, alza `RESA` come per ogni altra modifica al
modo in cui l'audio viene prodotto.

I file vanno nel bucket pubblico `brief-audio` di Supabase Storage e l'indirizzo finisce
nell'approfondimento (`audio`). Nell'app *Ascolta* suona quelli: continuano a schermo
bloccato, con i comandi sulla schermata di blocco, e non tacciono col telefono in silenzioso.
Se il file manca, l'app legge con la voce del browser; se c'è ma non arriva (niente rete),
lo dice e passa alla voce del telefono al tocco su ▶.

Circa quattro minuti per cinque approfondimenti, un MB ciascuno. Se il testo non cambia il
file non si rifà. L'impronta del testo (e della voce) sta **nel nome del file**
(`…/2026-09-30/<id>-<impronta>.m4a`): i file si tengono in cache per un anno, quindi un testo
corretto deve avere un indirizzo nuovo. La versione sostituita si toglie da Storage da sola.
Se cambi il modo in cui il testo viene detto (`speakable`, le pause), alza `RESA` in
`audio.py`. Se un approfondimento fallisce lo script esce con 1, e rilanciarlo rifà solo quello.
