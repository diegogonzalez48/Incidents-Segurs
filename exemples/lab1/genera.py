#!/usr/bin/env python3
"""Crea els registres del lab 1 (inventats). Cada grup té dades diferents.  Ús: genera.py GRUP CARPETA"""
import csv, datetime as dt, pathlib, random, sys

UTC = dt.timezone.utc
LOCAL = dt.timezone(dt.timedelta(hours=1))


def s(n):
    return dt.timedelta(seconds=n)


def cas(grup):
    r = random.Random(f'incidents-{grup}')
    return {'ip': f'203.0.113.{r.randint(20, 99)}', 'usuari': r.choice(['becari', 'suport', 'magatzem']),
            'port': r.randint(40000, 60000), 'inici': dt.datetime(2027, 2, 5, 1, r.randint(5, 25), 0, tzinfo=UTC),
            'intents': r.randint(140, 260), 'compte': r.choice(['backup2', 'sysupdate', 'svc-print']),
            'mb': r.randint(310, 890)}


def genera(grup, desti):
    c = cas(grup)
    r = random.Random(f'soroll-{grup}')
    desti.mkdir(parents=True, exist_ok=True)
    auth, web, cron, altres = [], [], [], []

    def iso(llista, h, text):
        llista.append((h, f'{h.astimezone(LOCAL).isoformat()} srv01 {text}'))

    def peticio(h, ip, cami, mida):
        web.append((h, f'{ip} - - [{h:%d/%b/%Y:%H:%M:%S} +0000] "GET {cami} HTTP/1.1" 200 {mida}'))

    dia = dt.datetime(2027, 2, 4, tzinfo=UTC)
    for _ in range(60):                       # feina normal, i intents d'internet que no entren
        h, pid, port = dia + s(r.randint(0, 172000)), r.randint(900, 3999), r.randint(40000, 60000)
        if r.random() < .4:
            iso(auth, h, f'sshd[{pid}]: Accepted publickey for ops from 10.10.10.5 port {port} ssh2')
        else:
            iso(auth, h, f'sshd[{pid}]: Failed password for invalid user admin from 198.51.100.{r.randint(2, 250)} port {port} ssh2')
    h = c['inici']
    for i in range(c['intents']):
        iso(auth, h, f"sshd[{4000 + i}]: Failed password for {c['usuari']} from {c['ip']} port {c['port'] + i % 90} ssh2")
        h += s(r.randint(1, 3))
    entra = h + s(4)
    iso(auth, entra, f"sshd[4999]: Accepted password for {c['usuari']} from {c['ip']} port {c['port']} ssh2")
    iso(auth, entra + s(65), f"sudo: {c['usuari']} : TTY=pts/0 ; PWD=/home/{c['usuari']} ; USER=root ; COMMAND=/usr/bin/bash")
    iso(auth, entra + s(190), f"useradd[5120]: new user: name={c['compte']}, UID=1099, GID=1099, home=/home/{c['compte']}, shell=/bin/bash")
    iso(auth, entra + s(205), f"usermod[5124]: add '{c['compte']}' to group 'sudo'")
    persist = entra + s(420)
    iso(cron, persist, 'crontab[5201]: (root) REPLACE (root)')
    for i in range(1, 9):
        iso(cron, persist + s(900 * i), f'CRON[{5300 + i}]: (root) CMD (/usr/local/lib/.cache/sync)')
    fuga = entra + s(1500)
    for _ in range(120):
        peticio(dia + s(r.randint(0, 172000)), f'10.10.20.{r.randint(10, 90)}', '/' + r.choice(['', 'comandes', 'clients', 'logo.png']), r.randint(300, 9000))
    peticio(fuga, c['ip'], '/static/tmp/clients-2027.tar.gz', c['mb'] * 1000000)
    altres += [(entra, 'fw01', f"PERMÈS tcp {c['ip']}:{c['port']} -> 10.10.10.11:22"),
               (fuga, 'fw01', f"PERMÈS tcp {c['ip']} -> 10.10.10.11:443, sortida {c['mb']} MB"),
               (dt.datetime(2027, 2, 5, 7, 52, tzinfo=UTC), 'telefon', 'Una clienta diu que ha rebut un correu amb les seves dades')]
    for nom, linies in (('auth.log', auth), ('access.log', web), ('cron.log', cron)):
        (desti / nom).write_text(''.join(t + '\n' for _, t in sorted(linies)), encoding='utf-8')
    with (desti / 'altres.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['hora', 'font', 'text'])
        w.writerows([h.isoformat(), font, text] for h, font, text in sorted(altres))
    return {'ip': c['ip'], 'usuari': c['usuari'], 'intents': str(c['intents']), 'entrada': f'{entra:%H:%M:%S}',
            'compte': c['compte'], 'persistencia': '/usr/local/lib/.cache/sync', 'megues': str(c['mb']), 'fuga': f'{fuga:%H:%M:%S}'}


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    genera(sys.argv[1], pathlib.Path(sys.argv[2]))
    print(f'Registres del grup {sys.argv[1]} a {sys.argv[2]}')
