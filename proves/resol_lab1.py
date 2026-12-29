"""Resol el lab 1 com ho faria una persona: només amb la línia de temps."""
import re, sys

t = open(sys.argv[1], encoding='utf-8').read()
hora, usuari, ip = re.search(r'^\S+ (\S+)Z\s+auth.log\s+srv01 sshd\S+ Accepted password for (\S+) from (\S+)', t, re.M).groups()
web = re.search(r'^\S+ (\S+)Z\s+access.log\s+' + re.escape(ip) + r' GET .* \((\d+) B\)', t, re.M)
print(f'''ip = {ip}
usuari = {usuari}
intents = {len(re.findall(f"Failed password for {usuari} from {re.escape(ip)} ", t))}
entrada = {hora}
compte = {re.search(r"new user: name=([^,]+)", t)[1]}
persistencia = {re.search(r"CMD [(](/usr/local[^)]+)", t)[1]}
megues = {int(web[2]) // 1000000}
fuga = {web[1]}''')
