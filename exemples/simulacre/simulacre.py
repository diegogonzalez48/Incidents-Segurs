#!/usr/bin/env python3
"""Exercici de taula: treu les notícies una a una i apunta què decidiu.  Ús: simulacre.py cas.json registre.md"""
import datetime as dt, json, pathlib, sys

if len(sys.argv) != 3:
    sys.exit(__doc__)
cas = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
registre = pathlib.Path(sys.argv[2])
if registre.exists():
    sys.exit(f'Ja existeix {registre}: no hi escric a sobre.')
with registre.open('w', encoding='utf-8') as f:
    f.write(f"# {cas['titol']}\n\n| Hora real | Hora del cas | Notícia | Què decidim i qui ho fa |\n| --- | --- | --- | --- |\n")
    print(f"\n{cas['titol']}\n{cas['context']}\n")
    for n in cas['noticies']:
        print(f"\n[{n['hora']}] {n['text']}\n    Pregunta: {n['pregunta']}")
        try:
            r = input('    Decisió: ').strip().replace('|', '/')
        except EOFError:
            r = ''
        f.write(f"| {dt.datetime.now():%H:%M:%S} | {n['hora']} | {n['text']} | {r or '**Sense decisió**'} |\n")
        f.flush()
print(f'\nDesat a {registre}. Ara compareu-lo amb el debat de la pàgina.')
