# Incidents segurs

**🌐 Web: <https://diegogonzalez48.github.io/Incidents-Segurs/>**

Què fer quan ja t'han atacat: contenir, guardar proves, reconstruir els fets, avisar a temps i tancar amb un informe. CFGS ASIX, perfil professional en ciberseguretat (suport per a 0374, 0378, C037, C038 i 0379). Unes 12 hores.

| Carpeta | Què fa |
| --- | --- |
| `exemples/recull` | Recull proves d'un Linux en marxa, amb registre i empremtes |
| `exemples/cronologia` | Ajunta registres de formats i fusos diferents en UTC |
| `exemples/terminis` | Calcula els terminis del RGPD i de NIS2 |
| `exemples/lab1` | Genera un cas inventat per grup i en corregeix les respostes |
| `exemples/simulacre` | Exercici de taula amb registre |

## Proves

```bash
sudo proves/prova.sh
```

Es fan a GitHub amb Ubuntu 26.04 quan canvien els guions i l'1 de cada mes.

**No provat:** el recull en un equip compromès de debò, l'aïllament amb nftables de la L2 en una màquina amb serveis, i els laboratoris amb alumnat.

El web es genera amb [Zensical](https://zensical.org/) i es publica a GitHub Pages amb cada `push` a `main` (Settings → Pages → Source: GitHub Actions).

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
