#!/usr/bin/env python3
"""Rigenera references/fonti/_registro.md da references/roster.json."""
import json, pathlib, datetime
base = pathlib.Path(__file__).resolve().parent.parent / "references"
roster = json.loads((base / "roster.json").read_text(encoding="utf-8"))
def righe(g):
    out = ["| Nome | Anni | Paese | Area | Approcci | Budget | Verifica |", "|---|---|---|---|---|---|---|"]
    for r in roster:
        if r["genere"] != g: continue
        out.append(f"| [{r['nome']}](../registi/{r['slug']}.md) | {r['nascita']}{('-'+str(r['morte'])) if r.get('morte') else ''} | {r['paese']} | {r['area']} | {', '.join(r['approcci'])} | {r['budget']} | {r.get('verifica','da verificare')} |")
    return "\n".join(out)
n = len(roster)
txt = f"""# Registro del roster ({n} maestri, generato il {datetime.date.today().isoformat()})
Generato da `scripts/genera_registro.py` a partire da `roster.json`: non modificare a mano.

## Donne
{righe('F')}

## Uomini
{righe('M')}
"""
(base / "fonti" / "_registro.md").write_text(txt, encoding="utf-8")
print("ok", n)
