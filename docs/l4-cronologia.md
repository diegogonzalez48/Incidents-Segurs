# L4 · Reconstruir els fets

!!! abstract "En 1 minut"
    Un registre sol explica un tros. Quan els poses tots **en una sola línia de temps i en la mateixa hora**, la història surt sola.

## El problema de les hores

El mateix segon, escrit per tres programes:

| Font | Com ho escriu |
| --- | --- |
| `auth.log` | `2027-02-05T02:28:24+01:00` |
| Nginx | `05/Feb/2027:01:28:24 +0000` |
| Tallafocs | `2027-02-05T01:28:24+00:00` |

Si els ordenes com a text, l'intrús sembla que surt abans d'entrar. **Passa-ho tot a UTC.**

!!! danger "🔒 Una hora sense fus no és una prova"
    «02:28» de quin lloc? El guió no ho endevina: compta la línia com a no entesa i t'avisa. I comprova també que el rellotge de l'equip anava bé: apunta la diferència amb un altre rellotge quan recullis.

## Ajuntar-ho

```bash
python3 exemples/lab1/genera.py 0 cas-0
python3 exemples/cronologia/cronologia.py cas-0 --desde 2027-02-05T01:28 --fins 2027-02-05T01:54
```

Resultat real, retallat:

```text
2027-02-05 01:28:24Z  auth.log    sshd[4999]: Accepted password for suport from 203.0.113.23 port 56181
2027-02-05 01:29:29Z  auth.log    sudo: suport : … USER=root ; COMMAND=/usr/bin/bash
2027-02-05 01:31:34Z  auth.log    useradd[5120]: new user: name=backup2, UID=1099 …
2027-02-05 01:31:49Z  auth.log    usermod[5124]: add 'backup2' to group 'sudo'
2027-02-05 01:35:24Z  cron.log    crontab[5201]: (root) REPLACE (root)
2027-02-05 01:50:24Z  cron.log    CRON[5301]: (root) CMD (/usr/local/lib/.cache/sync)
2027-02-05 01:53:24Z  access.log  203.0.113.23 GET /static/tmp/clients-2027.tar.gz -> 200 (488000000 B)
2027-02-05 01:53:24Z  fw01        PERMÈS tcp 203.0.113.23 -> 10.10.10.11:443, sortida 488 MB
```

## Llegir-ho com una història

| Pregunta | On és |
| --- | --- |
| **Com va entrar?** | Una contrasenya acceptada després de molts errors |
| **Què va aconseguir?** | `sudo`: ja és administrador |
| **Com es va assegurar de tornar?** | Un compte nou i una tasca cada 15 minuts |
| **Què es va endur?** | 488 MB per la web |
| **Encara hi és?** | La tasca continua executant-se |

Fixa't que **dues fonts independents** (web i tallafocs) diuen el mateix de la fuga. Això és molt més sòlid que una de sola.

## Fets, deduccions i buits

Marca cada frase de l'informe:

- **Fet**: «a les 01:28:24 es va acceptar la contrasenya de `suport`».
- **Deducció**: «probablement la va endevinar provant-ne moltes».
- **Buit**: «no sabem què fa `sync`; no tenim el fitxer».

!!! tip "Compte amb l'atribució"
    `203.0.113.23` és una adreça, no una persona. Pot ser un ordinador també atacat. Escriu «des de l'adreça», no «l'atacant és de…».

## Comprova què has après

??? question "No hi ha registres entre les 3:00 i les 5:00. Què escrius?"
    Que hi ha un buit, i les causes possibles: rotació, servei aturat o esborrat. L'absència de registres no prova que no passés res.

??? question "Què miraries a la resta de servidors?"
    Els mateixos rastres: l'adreça, el compte nou, el camí del fitxer. Són els **indicadors de compromís**. Si surten en un altre equip, l'incident és més gran.
