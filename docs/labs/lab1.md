# Lab 1 · La trucada de les 8:52

**2 hores, en parelles.** Una clienta ha rebut un correu amb les seves dades. Tens els registres de `srv01`, del web, del `cron` i del tallafocs. Què ha passat?

## Preparació

Cada grup té un cas diferent. Canvia el `3` pel vostre número:

```bash
python3 exemples/lab1/genera.py 3 cas-3
cp exemples/lab1/respostes.txt cas-3/
ls cas-3
```

Hi ha intents d'internet i feina normal barrejats: no tot el que és lleig és l'atac.

## Part A · Investiga (60 min)

Amb `cronologia.py`, `grep` i el cap, omple `cas-3/respostes.txt`:

| Clau | Pregunta |
| --- | --- |
| `ip` | Des de quina adreça van entrar? |
| `usuari` | Amb quin compte? |
| `intents` | Quantes contrasenyes d'**aquell compte des d'aquella adreça** van fallar? |
| `entrada` | A quina hora (UTC) va funcionar? |
| `compte` | Quin compte nou van crear? |
| `persistencia` | Quin fitxer s'executa cada 15 minuts? |
| `megues` | Quants megabytes van sortir? |
| `fuga` | A quina hora (UTC)? |

```bash
python3 exemples/lab1/comprova.py 3 cas-3/respostes.txt
```

??? tip "Pista 1"
    Comença pel final: qui ha baixat un fitxer molt gros? Després segueix aquella adreça cap enrere.

??? tip "Pista 2"
    `… | grep -c "Failed password for USUARI from ADREÇA "`

## Part B · Decideix (30 min)

1. Quines **tres** coses faries ara mateix, i en quin ordre?
2. Cal avisar l'autoritat? Fins quan tens temps? Fes servir `terminis.py`.
3. Netejar o reinstal·lar? Per què?
4. Escriu dues coses que **no** saps.

## Part C · Explica-ho (30 min)

Resum de direcció, de menys de 120 paraules, i una taula de cinc files amb la cronologia.

??? success "Orientacions per corregir la B"
    1. Aïllar `srv01` de la xarxa sense apagar-lo; recollir proves; bloquejar alhora el compte usat, el compte nou i l'adreça. Si algú apaga primer, ha perdut la memòria i el procés que s'executa cada 15 minuts.
    2. Sí, amb gairebé tota seguretat: són dades de clients i ja s'estan fent servir. El termini es compta des de la trucada (8:52 h local del 5 de febrer): dilluns 8 a les 8:52. I com que s'estan usant, probablement també cal avisar les persones.
    3. Reinstal·lar: hi ha hagut permisos d'administrador.
    4. Per exemple: què fa `sync`; si han saltat a altres equips; d'on va sortir el fitxer comprimit; si s'han emportat res més per un altre camí.

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| Respostes de la part A | 40 % |
| Decisions justificades i ordenades | 30 % |
| Fets separats de deduccions, i buits reconeguts | 15 % |
| El resum l'entén algú de fora | 15 % |

!!! note "Per al docent"
    El generador és públic: qui el llegeixi pot treure'n les respostes. Per avaluar, dona només la carpeta generada, amb un número de grup que no sàpiguen, i pregunta com hi han arribat.
