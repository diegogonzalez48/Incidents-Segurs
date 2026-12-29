# L6 · Treure'l i tornar

!!! abstract "En 1 minut"
    Netejar un equip compromès és apostar que ho has trobat tot. **Reinstal·lar** és no haver d'apostar.

## Netejar o reinstal·lar?

Si l'intrús ha estat administrador, **reinstal·la**. Pot haver canviat qualsevol fitxer, també els que fas servir per comprovar-ho. Al cas de la [L4](l4-cronologia.md) hi ha `sudo` a les 01:29: la decisió ja està presa.

## Abans de restaurar

| Pregunta | Si no la saps respondre… |
| --- | --- |
| **Per on va entrar?** | …tornarà a entrar pel mateix lloc |
| **Des de quan hi era?** | …pots restaurar una còpia que ja el porta a dins |
| **Què més ha tocat?** | …et deixes un altre equip |
| **Les còpies són bones?** | …mira [Còpies segures, lab 4](https://diegogonzalez48.github.io/Copies-Segures/labs/lab4-simulacre/) |

!!! danger "🔒 Dades de la còpia, programes no"
    Restaura **les dades** i instal·la el sistema i els programes des de l'origen. Una còpia de «tot» et pot tornar la tasca programada de l'intrús.

## Canviar les claus

Tot el que l'equip sabia s'ha de donar per perdut:

- [ ] Contrasenyes dels usuaris que hi entraven, i les seves claus SSH.
- [ ] Contrasenyes de bases de dades i claus d'API dels fitxers de configuració.
- [ ] Certificats amb la clau privada a l'equip: **revoca i emet** ([Certificats segurs](https://diegogonzalez48.github.io/Certificats-Segurs/)).
- [ ] Sessions obertes i galetes: tanca-les. Canviar la contrasenya no sempre ho fa.
- [ ] Si era un controlador de domini, el compte `krbtgt`, dues vegades i seguint la guia de Microsoft.

**L'ordre importa**: primer fora l'intrús, després les claus. Si ho fas al revés, veurà les noves.

## Tornar a poc a poc

1. Equip net, actualitzat i amb la porta d'entrada tancada.
2. Xarxa mínima: només el que necessita.
3. Més vigilància que abans, amb els indicadors del cas com a alerta.
4. Uns dies en observació abans de dir que s'ha acabat.

## Comprova què has après

??? question "Has esborrat el compte nou i la tasca programada. Pots donar-lo per net?"
    No. Has tret el que **has vist**. Amb permisos d'administrador pot haver-hi deixat una altra porta.

??? question "La còpia de dimecres és anterior a l'atac de divendres. Segur?"
    Només si has comprovat que l'entrada va ser divendres. El que veus divendres pot ser l'última fase. Busca els indicadors també dins de la còpia.
