#!/usr/bin/env python3
"""Ajunta registres de formats i fusos diferents en una sola línia de temps en UTC.

Ús: cronologia.py CARPETA [--desde AAAA-MM-DDTHH:MM] [--fins ...] [--filtra TEXT]
Fitxers que entén: *.log amb hora ISO i fus, access.log (nginx) i *.csv (hora,font,text).
"""
import argparse, csv, datetime as dt, pathlib, re, sys

UTC = dt.timezone.utc
NGINX = re.compile(r'^(\S+) \S+ (\S+) \[([^\]]+)\] "([^"]*)" (\d{3}) (\d+|-)')


def llegeix(cami):
    """Dona (hora UTC, font, text). El que no entén, ho compta i ho diu: no ho amaga."""
    dolentes = 0
    with cami.open(encoding='utf-8', errors='replace', newline='') as f:
        if cami.suffix == '.csv':
            for r in csv.DictReader(f):
                try:
                    yield dt.datetime.fromisoformat(r['hora']).astimezone(UTC), r['font'], r['text']
                except (ValueError, KeyError):
                    dolentes += 1
        else:
            for linia in f:
                linia = linia.rstrip('\n')
                if not linia:
                    continue
                m = NGINX.match(linia)
                try:
                    if m:
                        hora = dt.datetime.strptime(m[3], '%d/%b/%Y:%H:%M:%S %z')
                        text = f'{m[1]} {m[4]} -> {m[5]} ({m[6]} B)'
                    else:
                        cap, text = linia.split(' ', 1)
                        hora = dt.datetime.fromisoformat(cap)
                        if hora.tzinfo is None:
                            raise ValueError('sense fus horari')
                    yield hora.astimezone(UTC), cami.name, text
                except ValueError:
                    dolentes += 1
    if dolentes:
        print(f'AVÍS {cami.name}: {dolentes} línies que no he entès', file=sys.stderr)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('carpeta', type=pathlib.Path)
    p.add_argument('--desde')
    p.add_argument('--fins')
    p.add_argument('--filtra')
    a = p.parse_args()

    def hora(s):
        return dt.datetime.fromisoformat(s).replace(tzinfo=UTC) if s else None

    desde, fins = hora(a.desde), hora(a.fins)
    fets = [x for f in sorted(a.carpeta.iterdir()) if f.suffix in ('.log', '.csv') for x in llegeix(f)]
    for h, font, text in sorted(fets, key=lambda x: x[0]):
        if (desde and h < desde) or (fins and h > fins) or (a.filtra and a.filtra not in text):
            continue
        print(f'{h:%Y-%m-%d %H:%M:%S}Z  {font:<11} {text}')


if __name__ == '__main__':
    main()
