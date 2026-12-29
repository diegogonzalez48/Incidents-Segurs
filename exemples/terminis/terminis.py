#!/usr/bin/env python3
"""Calcula fins quan hi ha temps per avisar. No decideix si cal avisar: això ho fan persones.

Ús: terminis.py 2027-02-05T18:40+01:00
L'hora és quan en vau tenir CONEIXEMENT, no quan va començar l'atac.
"""
import calendar, datetime as dt, sys
from zoneinfo import ZoneInfo

AQUI = ZoneInfo('Europe/Madrid')


def mes_despres(d):
    a, m = (d.year + 1, 1) if d.month == 12 else (d.year, d.month + 1)
    return d.replace(year=a, month=m, day=min(d.day, calendar.monthrange(a, m)[1]))


def terminis(coneixement):
    if coneixement.tzinfo is None:
        raise ValueError("cal el fus horari, per exemple +01:00")
    u = coneixement.astimezone(dt.timezone.utc)      # se suma en UTC: el canvi d'hora no ho altera
    n72 = (u + dt.timedelta(hours=72)).astimezone(AQUI)
    return [('RGPD art. 33: autoritat de protecció de dades (72 h)', n72),
            ('NIS2 art. 23: alerta primerenca (24 h)', (u + dt.timedelta(hours=24)).astimezone(AQUI)),
            ('NIS2 art. 23: notificació (72 h)', n72),
            # L'informe final es compta des de la notificació; aquí, el cas més tardà.
            ('NIS2 art. 23: informe final (1 mes després de notificar)', mes_despres(n72))]


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        for que, quan in terminis(dt.datetime.fromisoformat(sys.argv[1])):
            print(f'{quan:%d/%m/%Y %H:%M}  {que}')
    except ValueError as e:
        sys.exit(f'Error: {e}')
