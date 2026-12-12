#!/usr/bin/env python3
"""
Porta nell'edizione le sezioni scritte dal cronista (fase 2 del risparmio token, dicembre 2026).

Il cronista (.claude/agents/cronista.md) scrive radar, social, banco e recap in un file suo,
data/cronista/<giorno>-sezioni.json, mentre il lettore legge gli articoli. La regia non le scrive
piu': cosi' la sua conversazione resta piccola, e ogni passo della corsa rilegge meno token.

    python3 pipeline/cronista.py fondi 2026-12-13            nell'edizione del giorno
    python3 pipeline/cronista.py fondi 2026-12-13 --brief X  in un'altra edizione (la prova a vuoto)
    python3 pipeline/cronista.py stato 2026-12-13            quante voci ha consegnato, senza scrivere

Si lancia UNA volta, prima del redattore: dopo, le correzioni del lint si fanno nell'edizione e una
seconda fusione le cancellerebbe. Le sezioni che il file non porta restano come sono nell'edizione
(se la regia ha scritto un ripiego, lo tiene). Esce 2 se il file manca o non e' completo.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

SEZIONI = ("radar", "social", "banco", "recap")
DIR = os.path.join(C.ROOT, "data", "cronista")


def percorso(day):
    return os.path.join(DIR, f"{day}-sezioni.json")


def leggi(day):
    p = percorso(day)
    if not os.path.exists(p):
        print(f"cronista: {p} non c'e' (il cronista non ha consegnato)")
        return None
    try:
        d = C.load_json(p)
    except ValueError as e:
        print(f"cronista: {p} non e' un JSON valido ({e})")
        return None
    if not isinstance(d, dict) or d.get("fine") is not True:
        print(f"cronista: {p} senza \"fine\": true, il file non e' completo")
        return None
    return d


def main():
    ap = argparse.ArgumentParser(description="le sezioni del cronista nell'edizione")
    ap.add_argument("azione", choices=["fondi", "stato"])
    ap.add_argument("day", nargs="?", default=C.today())
    ap.add_argument("--brief", help="edizione in cui fondere (default data/briefs/<giorno>.json)")
    a = ap.parse_args()

    d = leggi(a.day)
    if d is None:
        sys.exit(2)
    conti = ", ".join(f"{k} {len(d[k])}" for k in SEZIONI if isinstance(d.get(k), list))
    mancano = [k for k in SEZIONI if not isinstance(d.get(k), list)]
    print(f"cronista: {conti}" + (f" — mancano {', '.join(mancano)}" if mancano else ""))
    if d.get("nota"):
        print(f"cronista dice: {d['nota']}")
    if a.azione == "stato":
        return

    dst = a.brief or os.path.join(C.BRIEFS_DIR, f"{a.day}.json")
    if not os.path.exists(dst):
        print(f"cronista: l'edizione {dst} non c'e' ancora")
        sys.exit(2)
    b = C.load_json(dst)
    for k in SEZIONI:
        if isinstance(d.get(k), list):
            b[k] = d[k]
    C.save_json(dst, b)
    print(f"cronista: fuso in {os.path.relpath(dst, C.ROOT)}")


if __name__ == "__main__":
    main()
