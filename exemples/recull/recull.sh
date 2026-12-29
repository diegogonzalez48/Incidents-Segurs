#!/usr/bin/env bash
# Recull proves d'un Linux en marxa, del més volàtil al més estable. Només llegeix, tret de la carpeta de sortida.
# Ús: sudo ./recull.sh /mnt/usb/cas-001 "Nom de qui recull"
set -u
export LC_ALL=C TZ=UTC
desti="${1:?Cal la carpeta de sortida (millor un disc extern)}"
qui="${2:?Cal el nom de qui recull}"
[ -e "$desti" ] && { echo "Ja existeix: $desti. No escric sobre proves." >&2; exit 1; }
umask 077
mkdir -p "$desti" || exit 1
registre="$desti/00-registre.txt"

ordre() {            # ordre <fitxer> <ordre...>: desa la sortida i apunta hora i codi
  local fitxer="$1"; shift
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "$(date +%FT%TZ) NO HI ÉS   $*" >> "$registre"; return 0
  fi
  "$@" > "$desti/$fitxer" 2>> "$desti/01-errors.txt"
  echo "$(date +%FT%TZ) codi=$?  $*" >> "$registre"
}

{ echo "Recollit per: $qui"; echo "Equip: $(uname -n)"; echo "Inici: $(date +%FT%TZ)"
  echo "Usuari efectiu: $(id -un)"; } > "$registre"

# 1. El que desapareix en apagar
ordre 10-processos.txt     ps -eo pid,ppid,user,lstart,etime,args --forest
ordre 11-connexions.txt    ss -tunap
ordre 12-veins.txt         ip neigh
ordre 13-sessions.txt      who -a
ordre 14-fitxers-oberts.txt lsof -nP +L1
ordre 15-moduls.txt        lsmod
# 2. Configuració que es pot haver tocat
ordre 20-adreces.txt       ip addr
ordre 21-rutes.txt         ip route
ordre 22-tallafocs.txt     nft list ruleset
ordre 23-serveis.txt       systemctl list-units --type=service --all --no-pager
ordre 24-temporitzadors.txt systemctl list-timers --all --no-pager
ordre 25-accessos.txt      last -Faiw
# 3. Fitxers, amb les dates originals
llista=()
for f in /etc/passwd /etc/group /etc/sudoers /etc/sudoers.d /etc/ssh /etc/crontab /etc/cron.d \
         /var/spool/cron /etc/systemd/system /root/.ssh/authorized_keys /var/log; do
  [ -e "$f" ] && llista+=("${f#/}")
done
for f in /home/*/.ssh/authorized_keys /home/*/.bash_history; do [ -e "$f" ] && llista+=("${f#/}"); done
ordre 30-fitxers.tar.gz    tar -C / --exclude='*.key' --exclude='etc/ssh/ssh_host_*_key' -czf - "${llista[@]}"
echo "Final: $(date +%FT%TZ)" >> "$registre"

# 4. Empremtes: demostren que ningú ho ha canviat després
( cd "$desti" && find . -type f ! -name EMPREMTES.sha256 -print0 | sort -z | xargs -0 sha256sum > EMPREMTES.sha256 )
echo "Fet. Apunta aquesta empremta al full de custòdia:"
sha256sum "$desti/EMPREMTES.sha256" | cut -d' ' -f1
