# L3 · Guardar proves

!!! abstract "En 1 minut"
    Primer el que desapareix, després el que es queda. I de cada cosa, una **empremta** que demostri que ningú l'ha canviat.

## L'ordre de volatilitat

| Ordre | Què | Dura fins que… |
| --- | --- | --- |
| 1 | Memòria, processos, connexions | s'apaga, o segons |
| 2 | Fitxers temporals, sessions obertes | es reinicia |
| 3 | Registres | roten, o algú els esborra |
| 4 | Disc | s'hi escriu a sobre |
| 5 | Còpies, registres d'altres equips | caduquen |

## Recollir amb un guió

A mà t'oblidaràs alguna ordre i no apuntaràs l'hora. `recull.sh` ho fa sempre igual:

```bash
sudo exemples/recull/recull.sh /mnt/usb/cas-001 "Laia Puig"
```

??? example "El guió sencer"
    ```bash
    --8<-- "exemples/recull/recull.sh"
    ```

Fixa't en quatre decisions:

- **Escriu en un disc extern**, no al de l'equip: escriure-hi pot trepitjar fitxers esborrats.
- **Es nega a escriure sobre una carpeta que ja existeix.**
- **Apunta cada ordre** amb l'hora i si ha funcionat, també les que no hi són.
- **No s'emporta les claus privades** de l'equip: les proves viatgen i les llegeix més gent.

!!! warning "Els límits"
    Si l'intrús és administrador, `ps` i `ss` et poden mentir. Contrasta-ho amb el que veuen el tallafocs i el commutador. I aquest guió **no** copia la memòria ni el disc sencer: per a això, la instantània de la màquina virtual, o una imatge amb un bloquejador d'escriptura.

## La cadena de custòdia

L'empremta diu que **el fitxer** no ha canviat. El full de custòdia diu **qui l'ha tingut**. Calen les dues coses:

```bash
cd /mnt/usb/cas-001 && sha256sum -c EMPREMTES.sha256 | grep -v ': OK$'    # sense sortida: tot intacte
```

L'empremta final s'apunta **a mà al full**. Si només fos al costat dels fitxers, qui els canviés la podria tornar a calcular.

Treballa sempre amb una **còpia**. L'original, tancat amb clau.

## Prova-ho

1. Recull les proves de la teva màquina virtual i apunta l'empremta.
2. Un company canvia una lletra d'un fitxer. Troba quin.
3. Ara torna a calcular `EMPREMTES.sha256`. Què és l'únic que ho delata?

## Comprova què has après

??? question "Resposta del punt 3"
    L'empremta que vas escriure al paper. Per això s'apunta fora.

??? question "Has recollit les proves després de passar l'antivirus. Quin problema tens?"
    Que ha canviat dates d'accés, ha esborrat o mogut fitxers i ha aturat processos. Encara serveixen, però cal escriure que es va fer i a quina hora.
