#!/usr/bin/env bash
# Prova tots els guions del curs, en una carpeta temporal. Ús: sudo proves/prova.sh
set -euo pipefail
cd "$(dirname "$0")/.."
t=$(mktemp -d)
n=0; be() { n=$((n+1)); echo "BÉ $n · $1"; }
falla() { echo "FALLA · $1"; exit 1; }

exemples/recull/recull.sh "$t/cas" "Prova" > "$t/sortida"
( cd "$t/cas" && sha256sum --quiet -c EMPREMTES.sha256 ); be "el recull es verifica"
grep -q "codi=0  ps" "$t/cas/00-registre.txt"; be "els processos s'han desat"
if tar -tzf "$t/cas/30-fitxers.tar.gz" | grep -E 'ssh_host_.*_key$'; then falla "claus privades"; fi; be "no copia claus privades de l'equip"
if exemples/recull/recull.sh "$t/cas" "Prova" 2>/dev/null; then falla "sobreescriu"; fi; be "no escriu sobre proves"
echo x >> "$t/cas/10-processos.txt"
if ( cd "$t/cas" && sha256sum --status -c EMPREMTES.sha256 ); then falla "no detecta el canvi"; fi; be "un canvi es detecta"

for g in 1 2 3 7; do
  python3 exemples/lab1/genera.py "$g" "$t/g$g" >/dev/null
  python3 exemples/cronologia/cronologia.py "$t/g$g" > "$t/g$g.txt" 2> "$t/g$g.err"
  [ ! -s "$t/g$g.err" ]
  python3 proves/resol_lab1.py "$t/g$g.txt" > "$t/r$g"
  python3 exemples/lab1/comprova.py "$g" "$t/r$g" >/dev/null
done; be "el lab 1 es resol només amb la cronologia (4 grups)"
if python3 exemples/lab1/comprova.py 1 exemples/lab1/respostes.txt >/dev/null; then falla "buides"; fi; be "les respostes buides suspenen"
if cmp -s "$t/g1/auth.log" "$t/g2/auth.log"; then falla "iguals"; fi; be "cada grup té dades diferents"
printf '2027-02-05 sense format\n' > "$t/g1/estrany.log"
python3 exemples/cronologia/cronologia.py "$t/g1" 2>&1 >/dev/null | grep -q "1 línies"; be "avisa del que no entén"

python3 exemples/terminis/terminis.py 2027-02-05T18:40+01:00 | grep -q "^08/02/2027 18:40  RGPD"; be "72 h"
python3 exemples/terminis/terminis.py 2027-03-27T12:00+01:00 | grep -q "^30/03/2027 13:00  RGPD"; be "72 h amb canvi d'hora"
if python3 exemples/terminis/terminis.py 2027-02-05T18:40 2>/dev/null; then falla "sense fus"; fi; be "sense fus, error"
printf 'a\nb\nc\nd\ne\n' | python3 exemples/simulacre/simulacre.py exemples/simulacre/cas-factura.json "$t/reg.md" >/dev/null
[ "$(grep -c 'Sense decisió' "$t/reg.md")" = 1 ]; be "el simulacre desa el registre"
echo "$n de 13"
