# L7 · Informe i lliçons

!!! abstract "En 1 minut"
    Un informe és per a algú que **no hi era**. La direcció llegirà la primera pàgina; el tècnic que vingui darrere teu, la resta.

## L'estructura

| Part | Per a qui | Llargada |
| --- | --- | --- |
| **Resum**: què ha passat, què ha costat, què demanem | Direcció | Mitja pàgina, sense sigles |
| **Cronologia**, en UTC i en hora local | Tècnics, autoritat | La de la L4, neta |
| **Abast**: equips, comptes, dades i persones | Tothom | Una taula |
| **Causa** | Tècnics | Amb el grau de certesa |
| **Què s'ha fet i què falta** | Direcció | Amb responsable i data |
| **Annexos**: proves, empremtes, custòdia | Perit | Llista |

Compara:

> ❌ «S'ha detectat un accés no autoritzat via SSH amb escalada de privilegis i exfiltració.»

> ✅ «La matinada del 5 de febrer algú va endevinar la contrasenya d'un compte de suport i es va endur la llista de clients (488 MB). El servidor ja està aïllat. Demanem aprovar el segon factor per a tots els accessos remots.»

## La reunió de després

Una hora, la setmana següent, **sense buscar culpables**. Si algú té por de parlar, el proper incident s'amagarà.

1. Què va passar, i què ens pensàvem que passava en cada moment?
2. Què va anar bé per sort?
3. Què ens va fer perdre temps?
4. Què canviem? **Qui, i quin dia?**

!!! tip "Per què, cinc vegades"
    Va entrar perquè la contrasenya era fluixa. *Per què?* Ningú la comprovava. *Per què?* El compte no era a l'inventari. *Per què?* El va crear un proveïdor el 2023… La causa útil no és «en Pau va triar una mala contrasenya».

## Mesurar

| Mesura | Al cas de la L4 |
| --- | --- |
| Temps fins a detectar-ho | De les 01:28 a les 07:52 UTC: **6 h 24 min** |
| Qui ho va detectar | Una clienta, no nosaltres |

La segona fila és la que fa més mal, i la que més ajuda a decidir on invertir: [Monitoratge segur](https://diegogonzalez48.github.io/Monitoratge-Segur/).

## Comprova què has après

??? question "Què li falta a «Millorar les contrasenyes»?"
    Què exactament, qui i quan. Per exemple: «Segon factor a tots els accessos SSH. Responsable: Laia. Data: 19 de febrer».

## Repte

Escriu el resum de direcció del lab 1 en **menys de 120 paraules**. Dona'l a algú que no sigui d'informàtica i demana-li que t'expliqui què ha passat.
