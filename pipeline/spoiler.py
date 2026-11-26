"""Niente spoiler su GTA VI.

Il 26 novembre 2026 la sezione GTA VI ha raccontato come finisce il primo capitolo («la casa
incendiata e la teca rotta… Dolores viva sotto la scala»). Mike: «se non avessi finito il primo
capitolo mi avrebbe rovinato la sorpresa». Da allora la regola è dell'agente `gta`
(.claude/agents/gta.md), ma non basta fidarsi: questo filtro toglie da solo, prima che entri
nell'edizione, ogni voce che parla di storia, missioni, finali, scene e segreti nascosti, e il
lint lo ripete come errore.

Spoiler: cosa succede nella storia; le missioni, principali e secondarie, i loro nomi e chi ci
si incontra; i finali; le scene, i segreti e i contenuti che il gioco nasconde apposta; le
guide e le soluzioni. Non spoiler: musica e radio, cast e voci, vendite, prestazioni, voti,
patch, bug detti senza nominare la missione, luoghi della mappa che richiamano il mondo reale.
Nel dubbio, fuori: una voce persa costa meno di una sorpresa rovinata.
"""

import re

SPOILER = re.compile(
    r"\bcapitol[oi]\b|\bchapter|\bmission[ei]?\b|\bmissions?\b|\bquest(line)?s?\b|side quest"
    r"|\b(il|nel|del|al) finale\b|\bending\b|\bepilog|\bcutscene|\bscena nascosta|\bscene nascoste"
    r"|\bwalkthrough|\bguida\b|\bguide\b|\bsoluzion|\bcome (risolvere|completare|sbloccare|trovare|battere)"
    r"|\bhow to (solve|complete|unlock|find|beat|get)|\bboss\b|\bmuor[ei]|\bmuoiono"
    r"|\buccid|\bkill(s|ed)?\b|\bdies\b|\bdeath\b|\btrama\b|\bplot\b|\bspoiler|colpo di scena|\btwist\b"
    r"|\bsegret|\bsecret|easter egg|\bnascost[oaie]\b|\bhidden\b",
    re.I)

CAMPI_VOCE = ("title", "titolo", "orig", "nota", "note", "sintesi", "citazione", "segnale", "etichetta")


def trova(testo):
    """La parola che fa scattare il filtro, o None."""
    m = SPOILER.search(testo or "")
    return m.group(0) if m else None


def voce_spoiler(v):
    for k in CAMPI_VOCE:
        p = trova(v.get(k) if isinstance(v, dict) else None)
        if p:
            return p
    return None


def parla_di_gta(v):
    testo = " ".join(str(v.get(k) or "") for k in CAMPI_VOCE)
    return bool(re.search(r"\bGTA\b|Grand Theft Auto|Leonida|Vice City|Rockstar", testo, re.I))


def pulisci_sezione(g):
    """Toglie dalla sezione GTA VI le voci, le tappe e i problemi che fanno spoiler; svuota la
    sintesi se ne contiene uno. Torna l'elenco di quello che ha tolto, per dirlo a schermo."""
    tolti = []
    if not isinstance(g, dict):
        return tolti
    for chiave in ("voci", "tappe", "problemi"):
        restano = []
        for v in g.get(chiave) or []:
            p = voce_spoiler(v)
            if p:
                tolti.append(f"{chiave}: «{(v.get('title') or v.get('titolo') or v.get('etichetta') or '')[:60]}» ({p})")
            else:
                restano.append(v)
        if chiave in g:
            g[chiave] = restano
    p = trova(g.get("sintesi"))
    if p:
        tolti.append(f"sintesi ({p})")
        g["sintesi"] = ""
    return tolti


def pulisci_lista(voci, solo_gta=False):
    """Toglie da una lista di voci (le notizie GTA di riserva, le voci della scheda Games che
    parlano di GTA) quelle che fanno spoiler. Torna (lista pulita, tolti)."""
    restano, tolti = [], []
    for v in voci or []:
        if solo_gta and not parla_di_gta(v):
            restano.append(v)
            continue
        p = voce_spoiler(v)
        if p:
            tolti.append(f"«{(v.get('title') or '')[:60]}» ({p})")
        else:
            restano.append(v)
    return restano, tolti
