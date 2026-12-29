# L1 · Preparar-se

!!! abstract "En 1 minut"
    El dia de l'incident no és el dia de buscar el telèfon del proveïdor. Una pàgina escrita avui val més que un pla de vuitanta que ningú ha llegit.

## Els papers, no els càrrecs

| Paper | Què fa | Què NO fa |
| --- | --- | --- |
| **Qui coordina** | Decideix, reparteix i mira el rellotge | Tocar el teclat |
| **Qui investiga** | Recull i analitza | Parlar amb clients |
| **Qui comunica** | Dins, fora i amb les autoritats | Improvisar dades |
| **Qui apunta** | Hora, què s'ha fet i qui ho ha fet | Res més: és feina a temps complet |

En una empresa petita, dues persones se'ls reparteixen. L'important és que **qui coordina no investigui**: qui té el cap dins d'un registre no veu que han passat tres hores.

## Decisions que s'han de prendre abans

1. **Qui pot apagar la botiga en línia a les tres de la matinada?** Nom, i un substitut.
2. **Com parlarem si el correu ha caigut?** O si l'atacant el llegeix. Un grup de missatgeria que no depengui de l'empresa, i els telèfons en paper.
3. **Qui signa l'avís a l'autoritat?**
4. **A qui truquem de fora?** Proveïdor, asseguradora, advocat, delegat de protecció de dades.

!!! danger "🔒 La llista de contactes no pot ser al servidor"
    És la trampa clàssica: el pla d'incidents, dins de la carpeta que acaben de xifrar. Imprimeix-lo.

## El que has de tenir engegat abans

Sense això, a la [L4](l4-cronologia.md) no hi haurà res a mirar:

- [ ] **Registres enviats a una altra màquina.** Qui és administrador d'un servidor en pot esborrar els seus.
- [ ] **Rellotges sincronitzats** (NTP) a tot arreu. Comprova-ho: `timedatectl`.
- [ ] **Prou dies guardats.** Moltes intrusions es descobreixen setmanes després.
- [ ] **Inventari**: quins equips hi ha, de qui són i quines dades tenen.
- [ ] **Còpies que l'intrús no pugui esborrar**: [Còpies segures](https://diegogonzalez48.github.io/Copies-Segures/).
- [ ] **Un disc extern buit** amb els guions de recull.

## Prova-ho

Omple el full de contactes de la [plantilla A](annexos/plantilles.md) per a la vostra organització simulada, amb noms de la classe. Després, un altre grup us «truca» a l'hora que vulgui: quant trigueu a saber qui decideix?

## Comprova què has après

??? question "Per què cal una persona només per apuntar?"
    Perquè tres dies després ningú recorda si es va tallar la xarxa abans o després de canviar la contrasenya. L'informe, l'asseguradora i l'autoritat ho preguntaran.

??? question "Per què els registres han de ser en una altra màquina?"
    Perquè qui controla el servidor controla el que diu. Una còpia fora no es pot reescriure des de dins.
