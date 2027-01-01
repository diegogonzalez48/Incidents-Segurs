# L2 · La primera hora

!!! abstract "En 1 minut"
    Tres coses, en aquest ordre: **respira i apunta**, **talla la xarxa**, **no apaguis**. Gairebé tots els desastres de la primera hora venen de saltar-se'n una.

## Els primers cinc minuts

[![Apunta, avisa, aïlla, captura i decideix, amb el que es pot fer i el que no](assets/images/primera-hora.svg){ width="800" loading=lazy }](assets/images/primera-hora.svg)

1. Apunta l'hora i què has vist, amb una foto de la pantalla.
2. Avisa qui coordina. Per telèfon: el correu pot estar compromès.
3. **No** iniciïs sessió amb un compte d'administrador del domini a l'equip sospitós. La contrasenya pot quedar-hi, a l'abast de l'intrús.
4. No toquis els fitxers estranys, ni passis l'antivirus, ni reiniciïs.

## Contenir: tallar sense matar

| Opció | Què atura | Què es perd | Quan |
| --- | --- | --- | --- |
| **Aïllar de la xarxa** (cable, VLAN, tallafocs) | Que s'escampi i que surtin dades | Quasi res: la memòria hi continua | **Gairebé sempre la primera** |
| Bloquejar un compte | Aquella porta | Res | Quan saps quin és |
| Suspendre la màquina virtual | Tot | Res, si guardes l'estat | Màquines virtuals |
| **Apagar** | Tot | Memòria, connexions, processos | Només si continua destruint i no es pot aturar d'una altra manera |

A la pràctica, per a un servidor al Proxmox, desconnecta la targeta de xarxa virtual i fes una instantània **amb la memòria**. En un equip físic, treu el cable i apaga el Wi-Fi.

!!! danger "🔒 El cas en què sí que s'apaga"
    Si un programa està xifrant fitxers ara mateix i no el pots aturar, cada segon costa dades. Apaga, i apunta que ho has fet i per què. És una decisió, no un reflex.

## Contenir en silenci o de cop?

Si bloqueges **un** compte i l'intrús en té tres, li has dit que el busques. Quan sospitis de més d'una porta:

1. Mira sense tocar, amb un límit de temps acordat.
2. Fes la llista de tot el que cal tancar.
3. Tanca-ho **alhora**.

Si estan sortint dades o es destrueixen fitxers, no esperis: talla.

## Prova-ho

En una màquina virtual, practica l'aïllament i comprova que has deixat una porta per a tu:

```bash
# Deixa entrar només la màquina d'administració (10.10.10.5) i talla la resta
sudo nft -f - <<'FI'
table inet aillament {
  chain entra { type filter hook input priority -300; policy drop;
    iif lo accept
    ip saddr 10.10.10.5 tcp dport 22 accept }
  chain surt  { type filter hook output priority -300; policy drop;
    oif lo accept
    ip daddr 10.10.10.5 tcp sport 22 accept }
}
FI
sudo nft delete table inet aillament     # per tornar enrere
```

Millor encara si el tall es fa **fora** de l'equip, al commutador o al tallafocs: qui és administrador dins pot treure aquesta regla.

## Comprova què has après

??? question "La gerent demana apagar-ho tot «per si de cas». Què li dius?"
    Que tallar la xarxa atura l'atac igual i conserva la memòria, que és on es veu qui hi ha dins. Apagar és l'última opció, no la primera.

??? question "Per què no hi has d'entrar amb l'administrador del domini?"
    Perquè si l'intrús controla l'equip, pot capturar la credencial. Hauries convertit un servidor compromès en un domini compromès.
